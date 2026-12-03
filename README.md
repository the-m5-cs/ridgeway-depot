# ridgeway-depot

Warehouse inventory API for **Ridgeway Parts Depot**, a fictional auto-parts distributor.
All parts, bins, suppliers and keys in this repository are made up.

| Module | Purpose |
| --- | --- |
| `depot/inventory.py` | `/health`, `/parts/<sku>`, `/parts/search`, `/parts/low-stock` |
| `depot/labels.py` | `/labels/print` sends a bin label to a floor printer |
| `depot/picklists.py` | `/picklists/import` restores a pick list from the handheld app |
| `depot/suppliers.py` | Payments provider settings for supplier invoices |
| `config.yaml` | Printer queues and stock threshold |
| `data/parts.csv` | 180 sample parts |

## Run locally

```bash
pip install -r requirements-dev.txt
pytest
python run.py
```
