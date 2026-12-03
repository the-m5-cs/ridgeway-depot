def test_health(client):
    assert client.get("/health").get_json() == {"status": "ok"}


def test_get_part(client):
    part = client.get("/parts/RP-BR-1003").get_json()
    assert part["sku"] == "RP-BR-1003"


def test_unknown_part_is_404(client):
    assert client.get("/parts/RP-XX-0000").status_code == 404


def test_search_finds_by_name(client):
    rows = client.get("/parts/search?q=Oil filter").get_json()
    assert rows and all("Oil filter" in r["name"] for r in rows)


def test_low_stock_is_sorted(client):
    rows = client.get("/parts/low-stock").get_json()
    assert [r["qty"] for r in rows] == sorted(r["qty"] for r in rows)
