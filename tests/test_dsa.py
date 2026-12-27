import unittest
from dsa import LinkedList, HashTable, Stack, Queue, linear_search, bubble_sort, insertion_sort, suggest_matches

def item(i, name="Bottle", category="Bottle", location="Library", date="2026-12-20", kind="found"):
    return {"id":i,"name":name,"category":category,"location":location,"date":date,
            "report_type":kind,"status":"active","description":""}

class DSATests(unittest.TestCase):
    def test_linked_list_add_find_delete(self):
        ll=LinkedList(); ll.append(item(1)); ll.append(item(2))
        self.assertEqual(ll.find(2)["id"],2); self.assertEqual(ll.delete(1)["id"],1)
        self.assertEqual(len(ll.to_list()),1)
    def test_hash_collision_and_missing_key(self):
        ht=HashTable(capacity=3); ht.put("a",1); ht.put("d",2)
        self.assertEqual(ht.get("a"),1); self.assertEqual(ht.get("d"),2)
        self.assertIsNone(ht.get("missing"))
    def test_stack_lifo_and_empty(self):
        s=Stack(); self.assertIsNone(s.pop()); s.push(1); s.push(2)
        self.assertEqual(s.pop(),2); self.assertEqual(s.pop(),1); self.assertTrue(s.is_empty())
    def test_queue_fifo_and_empty(self):
        q=Queue(); self.assertIsNone(q.dequeue()); q.enqueue(1); q.enqueue(2)
        self.assertEqual(q.dequeue(),1); self.assertEqual(q.dequeue(),2); self.assertTrue(q.is_empty())
    def test_search_duplicate_and_no_match(self):
        data=[item(1,"Blue Bottle"),item(2,"Blue Bottle"),item(3,"Keys", "Keys")]
        self.assertEqual(len(linear_search(data,"blue")),2)
        self.assertEqual(linear_search(data,"not-present"),[])
    def test_both_sorts_same_result(self):
        data=[item(1,"Zebra"),item(2,"Apple"),item(3,"Mango")]
        self.assertEqual([x["name"] for x in bubble_sort(data)],["Apple","Mango","Zebra"])
        self.assertEqual(bubble_sort(data),insertion_sort(data))
    def test_match_reasons_and_no_match(self):
        lost=item(1,"Blue Bottle",kind="lost")
        index=HashTable(); index.put("bottle",[item(2,"Blue Bottle"),item(3,"Wallet","Wallet")])
        matches=suggest_matches(lost,index)
        self.assertEqual(matches[0]["item"]["id"],2)
        self.assertIn("similar item name",matches[0]["reasons"])
    def test_benchmark_sizes(self):
        from dsa import benchmark_algorithms
        self.assertEqual([x["size"] for x in benchmark_algorithms()],[50,100,500])

if __name__ == "__main__": unittest.main()
