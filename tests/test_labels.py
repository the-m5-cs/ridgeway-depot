import subprocess


def test_print_label_sends_to_printer(client, monkeypatch):
    calls = []
    monkeypatch.setattr(subprocess, "run", lambda *a, **kw: calls.append((a, kw)))
    resp = client.post("/labels/print", json={"sku": "RP-BR-1003", "printer": "dock-a"})
    assert resp.status_code == 200
    assert resp.get_json()["printed"] == "RP-BR-1003"
    assert len(calls) == 1


def test_print_label_unknown_sku(client):
    resp = client.post("/labels/print", json={"sku": "RP-XX-0000", "printer": "dock-a"})
    assert resp.status_code == 404
