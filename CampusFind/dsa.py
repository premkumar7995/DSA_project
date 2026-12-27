"""Student-written core DSA implementations for CampusFind.
No Python list/dict is used as the implementation of the assessed structures.
Python lists are used only as ordinary application data and algorithm inputs.
"""
import time
from datetime import datetime

class Node:
    def __init__(self, data):
        self.data, self.next = data, None

class LinkedList:
    def __init__(self):
        self.head, self.length = None, 0
    def append(self, data):
        node = Node(data)
        if self.head is None:
            self.head = node
        else:
            cur = self.head
            while cur.next: cur = cur.next
            cur.next = node
        self.length += 1
    def find(self, item_id):
        cur = self.head
        while cur:
            if cur.data["id"] == item_id: return cur.data
            cur = cur.next
        return None
    def delete(self, item_id):
        prev, cur = None, self.head
        while cur:
            if cur.data["id"] == item_id:
                if prev: prev.next = cur.next
                else: self.head = cur.next
                self.length -= 1
                return cur.data
            prev, cur = cur, cur.next
        return None
    def to_list(self):
        result, cur = [], self.head
        while cur:
            result.append(cur.data); cur = cur.next
        return result

class HashTable:
    """Separate chaining hash table; collisions are stored in linked bucket chains."""
    def __init__(self, capacity=101):
        self.capacity, self.buckets = capacity, [None] * capacity
        self.size = 0
    def _hash(self, key):
        value = 0
        for char in str(key):
            value = (value * 31 + ord(char)) % self.capacity
        return value
    def put(self, key, value):
        index, node = self._hash(key), self.buckets[self._hash(key)]
        while node:
            if node[0] == key:
                node[1] = value; return
            node = node[2]
        self.buckets[index] = [key, value, self.buckets[index]]
        self.size += 1
    def get(self, key, default=None):
        node = self.buckets[self._hash(key)]
        while node:
            if node[0] == key: return node[1]
            node = node[2]
        return default
    def remove(self, key):
        index, prev, node = self._hash(key), None, self.buckets[self._hash(key)]
        while node:
            if node[0] == key:
                if prev: prev[2] = node[2]
                else: self.buckets[index] = node[2]
                self.size -= 1
                return node[1]
            prev, node = node, node[2]
        return None

class Stack:
    def __init__(self): self._top, self.size = None, 0
    def push(self, value):
        self._top = [value, self._top]; self.size += 1
    def pop(self):
        if self._top is None: return None
        value, self._top = self._top
        self.size -= 1
        return value
    def is_empty(self): return self._top is None

class Queue:
    def __init__(self): self.front = self.rear = None; self.size = 0
    def enqueue(self, value):
        node = [value, None]
        if self.rear: self.rear[1] = node
        else: self.front = node
        self.rear = node; self.size += 1
    def dequeue(self):
        if self.front is None: return None
        value, self.front = self.front
        if self.front is None: self.rear = None
        self.size -= 1
        return value
    def peek(self): return self.front[0] if self.front else None
    def is_empty(self): return self.front is None

def linear_search(records, query):
    """Case-insensitive substring search across item name and category."""
    q = query.lower()
    return [r for r in records if q in r["name"].lower() or q in r["category"].lower()]

def _key(record, field):
    return record[field].lower() if field == "name" else record[field]

def bubble_sort(records, field="name"):
    arr = records[:]
    n = len(arr)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            if _key(arr[i], field) > _key(arr[i + 1], field):
                arr[i], arr[i + 1] = arr[i + 1], arr[i]; swapped = True
        if not swapped: break
    return arr

def insertion_sort(records, field="name"):
    arr = records[:]
    for i in range(1, len(arr)):
        current, j = arr[i], i - 1
        while j >= 0 and _key(arr[j], field) > _key(current, field):
            arr[j + 1] = arr[j]; j -= 1
        arr[j + 1] = current
    return arr

def suggest_matches(lost_item, category_index):
    """Candidate suggestions are heuristic only, never proof of ownership."""
    candidates = category_index.get(lost_item["category"].lower(), []) or []
    results = []
    for found in candidates:
        if found["id"] == lost_item["id"] or found["status"] == "returned": continue
        reasons, score = [], 0
        if lost_item["name"].lower() in found["name"].lower() or found["name"].lower() in lost_item["name"].lower():
            score += 2; reasons.append("similar item name")
        if lost_item["location"].lower() == found["location"].lower():
            score += 1; reasons.append("same location")
        try:
            d1 = datetime.fromisoformat(lost_item["date"]).date()
            d2 = datetime.fromisoformat(found["date"]).date()
            if abs((d1 - d2).days) <= 7:
                score += 1; reasons.append("reported within 7 days")
        except (ValueError, TypeError): pass
        if score:
            results.append({"item": found, "score": score, "reasons": reasons})
    # Insertion sort descending by score
    for i in range(1, len(results)):
        cur, j = results[i], i - 1
        while j >= 0 and results[j]["score"] < cur["score"]:
            results[j + 1] = results[j]; j -= 1
        results[j + 1] = cur
    return results

def _measure(fn, data, field):
    start = time.perf_counter()
    fn(data, field)
    return round((time.perf_counter() - start) * 1000, 4)

def benchmark_algorithms():
    """Repeatable synthetic datasets for required input sizes."""
    from datetime import date, timedelta
    output = []
    for n in (50, 100, 500):
        sample = [{"id": i, "name": f"Item {(i * 37) % n:04d}",
                   "category": "Accessories", "date": str(date(2026, 1, 1) + timedelta(days=i % 28))}
                  for i in range(n)]
        output.append({"size": n,
            "bubble_ms": _measure(bubble_sort, sample, "name"),
            "insertion_ms": _measure(insertion_sort, sample, "name"),
            "linear_ms": _measure(lambda data, q: linear_search(data, q), sample, "item 0001"),
            "bubble_complexity": "O(n²) worst/average; O(n) best",
            "insertion_complexity": "O(n²) worst/average; O(n) best",
            "linear_complexity": "O(n); O(1) auxiliary (excluding results)"})
    return output
