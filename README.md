# Powerlifting Total Predictor

Clean, minimal web app with two LightGBM models trained on OpenPowerlifting (1974-2018):

| Tab | Model file | Input | Avg error on unseen lifters |
|---|---|---|---|
| Next meet prediction | `model/model_next_meet.txt` | last meet + history | 21.9 kg (R² 0.95) |
| Quick estimate | `model/model_total.txt` | sex, equipment, bodyweight, age | 64.8 kg (R² 0.73) |

The "likely range" shown under each result comes from the models' real errors on held-out lifters
(10th to 90th percentile, 80% coverage). Values are stored in `model_meta.json`.

## Run on your computer
```
pip install -r requirements.txt
uvicorn index:app --reload        # web app (same code Vercel runs)
```
Streamlit version: `pip install streamlit` then `streamlit run streamlit_app.py`.

## Put it online
- **Vercel:** import the GitHub repo, no settings needed. `index.py` is the entrypoint and `public/index.html` the page.
- **Streamlit Community Cloud:** main file `streamlit_app.py`.

## Files
- `index.py` FastAPI API + page (Vercel)
- `public/index.html` the web UI
- `streamlit_app.py` Streamlit version of the UI
- `predictor.py` loads the models and makes predictions
- `model/` trained models
- `model_meta.json` metrics and category counts
- `test_api.py`, `test_app.py` quick checks: `python test_api.py`

Not training advice. Injuries, programming and meet conditions are not in the data.
