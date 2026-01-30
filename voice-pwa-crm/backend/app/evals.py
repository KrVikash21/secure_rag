import json
import pandas as pd
from extractor import extract

results = []
tests = json.load(open("evals/test_cases.json"))

for t in tests:
    out = extract(t["input"])
    results.append({
        "input": t["input"],
        "phone": out["customer"]["phone"],
        "pass": out["customer"]["phone"] == t["expected_phone"]
    })

df = pd.DataFrame(results)
df.to_excel("evals/eval_results.xlsx", index=False)
