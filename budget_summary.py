# Correct the budget consistently: increase contingency from 22,000 to 32,000 RON.
p=root/"budget/budget.csv"
s=p.read_text(encoding="utf-8").replace("Contingency reserve,1,lot,22000,22000","Contingency reserve,1,lot,32000,32000")
p.write_text(s, encoding="utf-8")
for rel in ["docs/PROJECT_RO.md","docs/PROJECT_EN.md"]:
    p=root/rel
    s=p.read_text(encoding="utf-8")
    s=s.replace("**Total estimativ: 450.000 RON**", "**Total estimativ: 450.000 RON**")
    s=s.replace("| personal și servicii specializate | 246.000 |", "| personal și servicii specializate | 236.000 |")
    s=s.replace("| rezervă de risc | 22.000 |", "| rezervă de risc | 32.000 |")
    s=s.replace("| **TOTAL** | **450.000** |", "| **TOTAL** | **450.000** |")
    s=s.replace("**Estimated total: RON 450,000**", "**Estimated total: RON 450,000**")
    s=s.replace("| staff and specialist services | 246,000 |", "| staff and specialist services | 236,000 |")
    s=s.replace("| contingency | 22,000 |", "| contingency | 32,000 |")
    p.write_text(s, encoding="utf-8")
p=root/"SOURCES.md"
p.write_text(p.read_text(encoding="utf-8").replace("https:// sport.gov.ro/", "https://sport.gov.ro/"), encoding="utf-8")
run=subprocess.run(["python", str(root/"src/budget_summary.py")], capture_output=True, text=True)
print(run.stdout)
