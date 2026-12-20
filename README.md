# Göz Hizası

<p align="center">
  <img src=".github/kapak.png" alt="Report: searching for Redoxon returns 72 products, searching for vitamin C returns none from the brand" width="100%">
</p>

<p align="center"><b>Who owns the first page of an online search? A digital shelf audit for one brand family on Trendyol and N11.</b></p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-PolyForm%20Noncommercial-0b2545" alt="license: PolyForm Noncommercial"></a>
  <a href="src/"><img src="https://img.shields.io/badge/Python-3-3776AB" alt="Python: 3"></a>
  <a href="cikti/"><img src="https://img.shields.io/badge/scan-8%20Sep%202026-0b2545" alt="scan: 8 Sep 2026"></a>
</p>

<p align="center">
  <a href="#what-it-found">What it found</a> · <a href="#run-it">Run it</a> · <a href="#method">Method</a> · <a href="README.tr.md">Türkçe</a>
</p>


"Göz hizası" means eye level. On a physical shelf that is the best place to be. Online, it is the first page of results.

## What it found

In one scan of 42 searches and 1,576 organic listings:

- Searching for **redoxon** on Trendyol returned 72 Redoxon products.
- Searching for **c vitamini** (vitamin C) returned 66 organic results, and none of them was Redoxon.
- The brand family held 8.2% of the organic shelf on average.

So shoppers who already know the brand find it. The others never see it. This is one day of public search results, and rankings change.

![Full dashboard with shelf share by category](cikti/goz-hizasi-01-ust.png)

## Run it

```bash
git clone https://github.com/FlyerFukas/goz-hizasi.git
cd goz-hizasi
pip install requests beautifulsoup4
python src/panel.py     # control panel at http://localhost:8000
```

The scan results are included, so `python src/pano.py` rebuilds the dashboard. A new Trendyol scan needs the [Firecrawl CLI](https://firecrawl.dev); N11 works without it. The interface is in Turkish.

## Method

| Metric | What it asks |
|---|---|
| Availability | Does the brand appear in the category search at all? |
| Visibility | Is it in the first 10 organic results? |
| Share of shelf | How many of the organic results belong to it? |
| Price compliance | How does its median price compare with the category? |

Sponsored listings are counted apart. Leaving them in pushed the shelf share from 8.2% to 13%. Medicines that cannot be sold online in Turkey are left out, so their absence is not counted as a gap. No language model touches the numbers.

The general version, for any brand, is [RafRadar](https://github.com/FlyerFukas/rafradar-kod).

## Independence

I built this in September 2026 as an independent case study for a trade marketing internship application. It is not affiliated with or endorsed by Bayer, and it uses only public e-commerce listings.

## Licence

Source-available. Free for noncommercial use under [PolyForm Noncommercial 1.0.0](LICENSE). Product and brand names belong to their owners.
