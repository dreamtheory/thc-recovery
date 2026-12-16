"""Expanded content for the inner pages (SEO content plan, December 2026).

Each module in this package defines X = {path: changes}. apply() merges them into
content.PAGES before the build. Changes may hold:
  set     dict of page fields to replace (lead, summary, facts, ...)
  pre     blocks inserted before the page's existing blocks
  at      [(index, block), ...] inserted at that position in the existing blocks
  add     blocks appended after the existing blocks
  faqs    [question, answer] pairs appended to the page's FAQs
  sources [label, url] pairs shown in a Sources list
  health  True for clinical pages: shows the clinical-review line (see content.REVIEW)
  crisis  True to show the sticky 988 / 911 bar
"""
import difflib
import importlib
import pkgutil

# Pairs that look alike but ask different things; both are kept.
DISTINCT = {
    ("can bipolar disorder be cured?", "is bipolar disorder hereditary?"),
    ("how is adjustment disorder different from depression?", "can adjustment disorder turn into depression?"),
    ("can people with schizophrenia live independently?", "are people with schizophrenia violent?"),
}


def _dedupe(faqs):
    """Later passes can repeat a question an earlier pass already answered; keep the first."""
    out = []
    for q, a in faqs:
        ql = q.lower()
        if any(difflib.SequenceMatcher(None, ql, k.lower()).ratio() > 0.75 and (k.lower(), ql) not in DISTINCT for k, _ in out):
            continue
        out.append([q, a])
    return out


def apply(pages):
    by = {p["path"]: p for p in pages}
    for m in sorted(pkgutil.iter_modules(__path__), key=lambda m: m.name):
        mod = importlib.import_module(f"{__name__}.{m.name}")
        for path, d in getattr(mod, "X", {}).items():
            p = by[path]
            p.update(d.get("set", {}))
            blocks = list(p["blocks"])
            for i, b in sorted(d.get("at", []), key=lambda x: -x[0]):
                blocks.insert(i, b)
            p["blocks"] = list(d.get("pre", [])) + blocks + list(d.get("add", []))
            p["faqs"] = list(p["faqs"]) + [list(f) for f in d.get("faqs", [])]
            for k in ("sources", "health", "crisis"):
                if k in d:
                    p[k] = d[k]
    for p in pages:
        p["faqs"] = _dedupe(p["faqs"])
