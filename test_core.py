import unittest
from core import search, chunks
class RetrievalTests(unittest.TestCase):
    def test_rank(self):
        hits = search("## Billing\nInvoices paid within 30 days.\n## Travel\nRail tickets are reimbursed.", "When are invoices paid?")
        self.assertEqual(hits[0]["source"], "Billing")
    def test_no_match(self):
        self.assertEqual(search("Cats sleep.", "quantum"), [])
    def test_empty(self):
        with self.assertRaises(ValueError): chunks("")
if __name__ == "__main__": unittest.main()
