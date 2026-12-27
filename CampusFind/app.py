
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from database import (
    init_db, load_items, save_item, delete_item, update_item,
    update_item_status, load_claims, save_claim, update_claim,
    restore_item
)
from dsa import (
    LinkedList, HashTable, Stack, Queue,
    linear_search, bubble_sort, insertion_sort,
    suggest_matches, benchmark_algorithms
)
from datetime import date
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "campusfind-demo-key")

init_db()

items = LinkedList()
id_index = HashTable()
name_index = HashTable()
category_index = HashTable()
deleted_stack = Stack()
claim_queue = Queue()


def rebuild_structures():
    global items, id_index, name_index, category_index

    items = LinkedList()
    id_index = HashTable()
    name_index = HashTable()
    category_index = HashTable()

    for item in load_items():
        items.append(item)
        id_index.put(str(item["id"]), item)
        name_index.put(item["name"].strip().lower(), item)

        if item["report_type"] == "found":
            key = item["category"].lower()
            found = category_index.get(key, []) or []
            found.append(item)
            category_index.put(key, found)


rebuild_structures()

for claim in load_claims():
    if claim["status"] == "pending":
        claim_queue.enqueue(claim)


def all_items():
    return items.to_list()


# DASHBOARD
@app.route("/")
def home():
    records = all_items()

    return render_template(
        "index.html",
        items=records,
        lost=sum(x["report_type"] == "lost" for x in records),
        found=sum(x["report_type"] == "found" for x in records),
        returned=sum(x["status"] == "returned" for x in records),
        pending=sum(c["status"] == "pending" for c in load_claims())
    )


# ITEM LIST
@app.route("/items")
def item_list():
    records = all_items()

    q = request.args.get("q", "").strip()
    category = request.args.get("category", "").strip()
    sort_by = request.args.get("sort", "name")
    algorithm = request.args.get("algorithm", "insertion")

    if q:
        records = linear_search(records, q)

    if category:
        records = [
            x for x in records
            if x["category"].lower() == category.lower()
        ]

    if sort_by in ("name", "date"):
        if algorithm == "bubble":
            records = bubble_sort(records, sort_by)
        else:
            records = insertion_sort(records, sort_by)

    categories = sorted(set(x["category"] for x in all_items()))

    return render_template(
        "items.html",
        items=records,
        q=q,
        category=category,
        categories=categories,
        sort_by=sort_by,
        algorithm=algorithm
    )


# REPORT LOST / FOUND ITEM
@app.route("/report", methods=["GET", "POST"])
def report():

    if request.method == "POST":

        data = {
            "name": request.form.get("name", "").strip(),
            "category": request.form.get("category", "").strip(),
            "description": request.form.get("description", "").strip(),
            "location": request.form.get("location", "").strip(),
            "date": request.form.get("date", "").strip() or str(date.today()),
            "report_type": request.form.get("report_type", "").strip(),
            "status": "active"
        }

        if not data["name"] or not data["category"] or not data["location"]:
            flash("Please fill all required fields.", "error")
            return redirect(url_for("report"))

        if data["report_type"] not in ("lost", "found"):
            flash("Please select Lost or Found.", "error")
            return redirect(url_for("report"))

        item_id = save_item(data)

        data["id"] = item_id

        rebuild_structures()

        flash("Item reported successfully!", "success")

        return redirect(url_for("item_list"))

    return render_template("report.html", item=None, editing=False)


# EDIT ITEM
@app.route("/items/<int:item_id>/edit", methods=["GET", "POST"])
def edit_item(item_id):

    item = id_index.get(str(item_id))

    if not item:
        flash("Item not found.", "error")
        return redirect(url_for("item_list"))

    if request.method == "POST":

        updated = dict(item)

        for key in [
            "name", "category", "description",
            "location", "date", "report_type"
        ]:
            updated[key] = request.form.get(key, "").strip()

        if not updated["name"] or not updated["category"] or not updated["location"]:
            flash("Please fill all required fields.", "error")
            return redirect(url_for("edit_item", item_id=item_id))

        if updated["report_type"] not in ("lost", "found"):
            flash("Invalid report type.", "error")
            return redirect(url_for("edit_item", item_id=item_id))

        update_item(updated)
        rebuild_structures()

        flash("Item updated successfully!", "success")

        return redirect(url_for("item_list"))

    return render_template(
        "report.html",
        item=item,
        editing=True
    )


# DELETE ITEM
@app.route("/items/<int:item_id>/delete", methods=["POST"])
def remove_item(item_id):

    item = id_index.get(str(item_id))

    if item:
        deleted_stack.push(item)
        delete_item(item_id)
        rebuild_structures()
        flash("Item deleted. You can undo this action.", "success")
    else:
        flash("Item not found.", "error")

    return redirect(url_for("item_list"))


# UNDO DELETE
@app.route("/undo", methods=["POST"])
def undo():

    item = deleted_stack.pop()

    if item is None:
        flash("Nothing to undo.", "error")
    else:
        restore_item(item)
        rebuild_structures()
        flash("Last deleted item restored!", "success")

    return redirect(url_for("item_list"))


# MATCH SUGGESTIONS
@app.route("/matches/<int:item_id>")
def matches(item_id):

    item = id_index.get(str(item_id))

    if not item:
        flash("Item not found.", "error")
        return redirect(url_for("item_list"))

    suggestions = suggest_matches(item, category_index)

    return render_template(
        "matches.html",
        item=item,
        suggestions=suggestions
    )


# CLAIM MANAGEMENT
@app.route("/claims", methods=["GET", "POST"])
def claims():

    if request.method == "POST":

        item_id = request.form.get("item_id", type=int)
        claimant = request.form.get("claimant", "").strip()
        details = request.form.get("details", "").strip()

        item = id_index.get(str(item_id)) if item_id else None

        if (
            not item
            or item["report_type"] != "found"
            or item["status"] == "returned"
            or not claimant
        ):
            flash("Invalid claim details.", "error")
        else:
            claim = {
                "item_id": item_id,
                "claimant": claimant,
                "details": details,
                "status": "pending"
            }

            claim_id = save_claim(claim)
            claim["id"] = claim_id
            claim_queue.enqueue(claim)

            flash("Claim submitted successfully!", "success")

        return redirect(url_for("claims"))

    found_items = [
        x for x in all_items()
        if x["report_type"] == "found"
        and x["status"] != "returned"
    ]

    return render_template(
        "claims.html",
        claims=load_claims(),
        found_items=found_items
    )


# PROCESS CLAIM
@app.route("/claims/process", methods=["POST"])
def process_claim():

    action = request.form.get("action")
    claim_id = request.form.get("claim_id", type=int)

    if action not in ("approve", "reject"):
        flash("Invalid action.", "error")
        return redirect(url_for("claims"))

    pending = [
        c for c in load_claims()
        if c["status"] == "pending"
    ]

    if not pending or pending[0]["id"] != claim_id:
        flash("Please process claims in FIFO order.", "error")
        return redirect(url_for("claims"))

    claim = claim_queue.dequeue()

    if claim is None or claim["id"] != claim_id:
        flash("Claim queue mismatch. Please restart the application.", "error")
        return redirect(url_for("claims"))

    status = "approved" if action == "approve" else "rejected"

    update_claim(claim_id, status)

    if status == "approved":
        update_item_status(claim["item_id"], "returned")
        rebuild_structures()

    flash(f"Claim {status} successfully.", "success")

    return redirect(url_for("claims"))


# PERFORMANCE
@app.route("/performance")
def performance():

    results = benchmark_algorithms()

    return render_template(
        "performance.html",
        results=results
    )


# API
@app.route("/api/items")
def api_items():
    return jsonify(all_items())


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=int(os.environ.get("PORT", 5000)),
        debug=True
    )
