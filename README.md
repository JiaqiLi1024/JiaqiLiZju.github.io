# Mol-AI-Qlab · 李佳琦实验室

Bilingual lab website and academic profile at ShanghaiTech University.

- [Lab](https://jiaqili1024.github.io/JiaqiLiZju.github.io/) · [中文](https://jiaqili1024.github.io/JiaqiLiZju.github.io/zh/)
- [Jiaqi Li](https://jiaqili1024.github.io/JiaqiLiZju.github.io/about/) · [Publications](https://jiaqili1024.github.io/JiaqiLiZju.github.io/publications/)

## Editing

Edit the shared content and templates in [_lab/build.py](_lab/build.py). List contact addresses in `EMAILS`, primary address first. Append papers to the `papers` list to keep the featured papers and software references stable. Update the English and Chinese text together in each `tr()` call.

Run `python3 _lab/build.py` from this directory with Python 3.9 or later. Commit the generated HTML and sitemap together with the source. No external packages are needed. Open `index.html` directly for local review.

The shared stylesheet, navigation, filters, and schematic illustrations live in `lab/`. The illustrations use synthetic points and do not represent measurements. The site has no external scripts, web fonts, tracking tags or API dependencies.

## Publishing

GitHub Pages serves the root of the publishing branch. The Jekyll exclusions in `_config.yml` keep the original Academic Pages examples out of the rendered website. The existing repository license is preserved. If the Pages address changes, update `URL` in the generator and `url` and `baseurl` in the configuration, then regenerate.
