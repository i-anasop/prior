# Contributing

Thanks for helping improve Prior.

## Set up

```bash
git clone https://github.com/i-anasop/prior.git
cd prior
pip install pytest pillow
python -m pytest -q tests
```

## Change the app or the landing page

1. Edit `src/index.template.html` or `src/landing.html`.
2. Run `python scripts/build_site.py` to rebuild `web/`.
3. Commit the source and the rebuilt `web/` together. CI fails if they disagree.

## Change the model

1. Run `notebooks/bayesian_analysis.ipynb` in Colab or locally.
2. Copy the new `prior_model.json` to `model/`.
3. Rebuild the site and run the tests.

## Style and safety

- Use short, conventional commit messages (`feat`, `fix`, `docs`, `test`, `ci`, `refactor`).
- Escape anything a visitor types before it reaches `innerHTML`.
- Keep the interface minimal and accessible, and keep probabilities explainable.
- Do not add features that need a server or collect user data.
