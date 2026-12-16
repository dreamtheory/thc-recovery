# The Healthier Choice Recovery: website and Sanity Studio

The rebuilt website for The Healthier Choice Recovery (THC Recovery), an outpatient addiction and
mental health treatment center in Sherman Oaks, and the Sanity Studio that holds its content.
Same setup as the Bournewood build: a static site generated from Python, plus a Studio whose schema
matches it.

- **Sanity project:** THC Recovery (`su8r8ion`), organization `ocowkrmdk`
- **Dataset:** `production`
- **Sanity:** v7, TypeScript

```
site/            the website (serve this folder as the web root)
sitegen/         the generator: content.py (inner pages), home.py (homepage), build.py, art.py, tools.py
schemaTypes/     the Sanity schema
structure/       the Studio sidebar
```

## Build the website

```bash
python3 sitegen/build.py     # Python 3.9+, no dependencies
cd site && python3 -m http.server   # preview at http://localhost:8000
```

Builds the homepage and 61 inner pages, and writes `sitegen/pages.ndjson` and `sitegen/home.json`
(the same content as Sanity documents). See `sitegen/README.md`.

## Run the Studio

```bash
npm install
npm run dev        # http://localhost:3333 (already allowed as a CORS origin)
```

## Content in Sanity

Already in the dataset: **Site settings** (phones, address, DHCS license, NPI, insurers) and the
**Homepage**. To load the 61 inner pages:

```bash
npx sanity login
npx sanity dataset import sitegen/pages.ndjson production --replace
```

That replaces the `page-*` documents by id, so it is safe to rerun after each build.

## Deploy the Studio

```bash
npm run deploy     # first time: choose a hostname, e.g. thc-recovery, then paste the appId into sanity.cli.ts
```

## The schema

| Type | Kind | What it's for |
| --- | --- | --- |
| `homePage` | singleton | Every homepage section: hero and chooser, approach, every step counts, programs, admissions steps, insurance, location, questions, finder, closing |
| `siteSettings` | singleton | Phones, address, Instagram, DHCS license, NPI, Joint Commission, insurers, disclaimer |
| `page` | document | Every inner page: programs, therapies, addictions, areas served, admissions, FAQs… |
| `article`, `author` | documents | Blog |
| `testimonial` | document | Empty for now: add only testimonials you have written permission to use |
