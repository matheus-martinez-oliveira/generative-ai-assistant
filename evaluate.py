import json
from assistant import KnowledgeBase
kb=KnowledgeBase("knowledge")
cases=[("How many paid vacation days?", "leave.md:1"),("Where report suspected phishing?", "security.md:1"),("When submit expense claims?", "expenses.md:1"),("How many remote work days?", "remote.md:1"),("What is the capital of Mars?", None),("Explain quantum entanglement", None)]
rows=[]
for q,expected in cases:
    hits=kb.retrieve(q)
    actual=hits[0]["id"] if hits else None
    rows.append({"question":q,"expected":expected,"actual":actual,"correct":actual==expected})
print(json.dumps({"cases":rows,"accuracy":sum(r["correct"] for r in rows)/len(rows)},indent=2))
assert all(r["correct"] for r in rows)
