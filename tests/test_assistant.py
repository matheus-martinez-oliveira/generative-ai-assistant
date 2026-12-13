import json
import unittest
from pathlib import Path
from assistant import KnowledgeBase, answer

class Tests(unittest.TestCase):
    def setUp(self):
        self.kb = KnowledgeBase(Path(__file__).resolve().parents[1]/"knowledge")
    def test_retrieval(self):
        for q, expected in [("vacation requests","leave.md:1"),("phishing emails","security.md:1"),("expense claims","expenses.md:1"),("remote work","remote.md:1")]:
            self.assertEqual(self.kb.retrieve(q)[0]["id"], expected)
    def test_unknown(self):
        self.assertEqual(answer("quantum astronomy",self.kb)["mode"],"abstain")
    def test_extractive(self):
        self.assertIn("14 calendar days",answer("vacation requests",self.kb)["answer"])
    def test_valid_generation(self):
        r=answer("vacation requests",self.kb,lambda s,p:json.dumps({"answer":"14 days","citations":["leave.md:1"]}))
        self.assertEqual(r["mode"],"generative")
    def test_invalid_citation(self):
        with self.assertRaises(ValueError):
            answer("vacation requests",self.kb,lambda s,p:json.dumps({"answer":"fake","citations":["fake.md:1"]}))
    def test_invalid_json(self):
        with self.assertRaises(ValueError):
            answer("vacation requests",self.kb,lambda s,p:"not JSON")
