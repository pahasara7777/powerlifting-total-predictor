"""Quick checks for the Vercel API: python test_api.py"""
from fastapi.testclient import TestClient
from index import app

c = TestClient(app)
assert "Powerlifting" in c.get("/").text
o = c.get("/api/options").json()
assert "Raw" in o["equipment"] and o["federations"] and o["countries"]
q = c.post("/api/quick", json=dict(sex="Male", equipment="Raw", bodyweight=83, age=None)).json()
assert q["lo"] < q["pred"] < q["hi"]
n = c.post("/api/next", json=dict(sex="Male", equipment="Raw", age=25, bodyweight=83, prev_bodyweight=83,
           squat=180, bench=120, deadlift=220, days_since=120, n_prior=3)).json()
assert n["lo"] < n["pred"] < n["hi"] and abs(sum(n["shares"]) - 1) < 1e-9
assert c.post("/api/quick", json=dict(sex="X", equipment="Raw", bodyweight=83)).status_code == 422
print("api good", round(q["pred"]), round(n["pred"]))
