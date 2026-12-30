import hashlib, hmac, json, os
os.environ.update(DATABASE_URL="sqlite:///./test.db", OLLAMA_MODEL="", ADMIN_KEY="k",
                  WHATSAPP_APP_SECRET="s", WHATSAPP_VERIFY_TOKEN="v", SIMULATOR_ENABLED="true")
import httpx, pytest
from fastapi.testclient import TestClient
from app import ai
from app.db import Base, engine
from app.logic import score
from app.main import app

c, H, URL = TestClient(app), {"X-Admin-Key": "k"}, "/api/v1/webhooks/whatsapp"

@pytest.fixture(autouse=True)
def fresh():
    Base.metadata.drop_all(engine); Base.metadata.create_all(engine)

def say(text):
    return c.post("/api/v1/simulator/messages", headers=H, json={"phone": "+97150000", "text": text}).json()["reply"]

def get(name):
    return c.get(f"/api/v1/{name}", headers=H).json()

def signed(body, secret=b"s"):
    raw = json.dumps(body).encode()
    return c.post(URL, content=raw, headers={"X-Hub-Signature-256": "sha256=" + hmac.new(secret, raw, hashlib.sha256).hexdigest()})

PAYLOAD = {"entry": [{"changes": [{"value": {"messages": [
    {"from": "97150", "id": "m1", "type": "text", "text": {"body": "I need AC repair"}}]}}]}]}

def test_verification():
    q = "?hub.mode=subscribe&hub.challenge=42&hub.verify_token="
    assert c.get(URL + q + "v").text == "42"
    assert c.get(URL + q + "x").status_code == 403

def test_signature_and_payload():
    assert signed(PAYLOAD, b"bad").status_code == 401
    assert signed({"nope": 1}).status_code == 422

def test_duplicate():
    signed(PAYLOAD); signed(PAYLOAD)
    assert len(get("leads")) == 1
    assert len(get("conversations/1/messages")) == 2

def test_end_to_end():
    for t in ["Hi, I need AC repair", "Andheri, Mumbai", "My AC is not cooling", "Today if possible", "5pm"]:
        say(t)
    lead = get("leads")[0]
    assert (lead["score"], lead["grade"]) == (100, "HOT")
    assert lead["data"]["location"] == "Andheri, Mumbai"
    assert len(get("bookings")) == 1

def test_scoring():
    assert score({"service_type": "x"})[:2] == (20, "COLD")
    assert score({"service_type": "x", "urgency": "HIGH", "contact": "1"})[:2] == (55, "WARM")

def test_escalate_and_resolve():
    say("I want a human")
    assert say("hello?") is None
    r = c.patch("/api/v1/escalations/1", headers=H, json={"agent": "A", "resolved": True})
    assert r.json()["resolved"] and say("I need plumbing")

def test_bad_ai_output_falls_back(monkeypatch):
    monkeypatch.setenv("OLLAMA_MODEL", "x")
    req = httpx.Request("POST", "http://x")
    monkeypatch.setattr(httpx, "post", lambda *a, **k: httpx.Response(200, json={"message": {"content": "junk"}}, request=req))
    assert ai.extract("AC broken", None)["service_type"] == "AC Repair"

def test_admin_required():
    assert c.get("/api/v1/leads").status_code == 401
