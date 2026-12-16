# Site generator

```bash
python3 sitegen/build.py     # Python 3.9+, no dependencies
```

Writes `site/index.html` (from `home.py`), one `site/<path>/index.html` per page in `content.py`,
and the Sanity exports `pages.json`, `pages.ndjson` (inner pages) and `home.json` (homepage).

| File | What it is |
| --- | --- |
| `content.py` | Every inner page, plus the shared facts at the top (phones, address, license, insurers). Search it for `CONFIRM` |
| `home.py` | Homepage content (`HOME`) and the code that fills `home.html` |
| `home.html` | Homepage markup and script, with `%%PLACEHOLDERS%%` |
| `build.py` | Templates: menu, hero, section types, insurance and contact forms, footer, structured data |
| `tools.py` | Interactive blocks: self-checks (PHQ-9, GAD-7, AUDIT-C, CAGE-AID), signs checklists, level-of-care finder, checklists, tabs, safety plan |
| `art.py` | Photo helpers (`PHOTOS`), the THC mark, and the older drawn scenes |
| `expand/` | Optional extra content merged into pages (empty; see `expand/__init__.py`) |

## Before launch

- **Forms:** the insurance check and contact form validate but send nothing until `data-endpoint`
  is set (in `build.py`: `insurance_block` and `contact_block`) to a HIPAA-appropriate form handler.
  Until then they ask people to call. The insurance form collects a member ID and date of birth, so
  the handler must be one the client has a BAA with.
- **Clinical review:** health pages show "Clinical review pending" until `REVIEW` in `content.py`
  (or `reviewedBy` / `reviewedOn` in Sanity) is filled.
- **Facts to confirm** (search `CONFIRM`): Joint Commission accreditation, the medical cannabis
  wording, parking.
- **Screeners:** PHQ-9, GAD-7 and AUDIT-C are free to use. Confirm CAGE-AID permissions.
- **Not rebuilt:** blog and privacy policy (the footer links to the live privacy policy).
