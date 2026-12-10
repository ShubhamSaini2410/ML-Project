# Applied machine learning notebooks

Two small projects showing how to turn tabular data into reproducible experiments, compare with a baseline, and explain what the results do and do not show.

| Project | What it demonstrates | Evaluation |
| --- | --- | --- |
| [BigMart Sales Prediction](Bigmart.ipynb) | Retail data exploration, missing-value handling, categorical encoding, and gradient boosting | Training-median baseline; held-out MAE, RMSE, and R² |
| [Heart-Dataset Classification](HeartDisease.ipynb) | Stratified splitting, preprocessing in a pipeline, and training-only tuning of logistic regression | Majority-class baseline, held-out ROC AUC, balanced accuracy, F1, accuracy, and a confusion matrix |

## Run on Windows (PowerShell)

From the repository folder, with Python 3.11 or 3.12 installed:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyterlab
```

Use `py -3.11` in the first command if you installed 3.11. Open either notebook in JupyterLab and choose **Run → Run All Cells**. No data download is needed for the default demo. The generated rows are fictional and the reported metrics only demonstrate that the workflow runs.

## Real-data mode (optional)

- **BigMart:** Set `USE_DEMO = False` only if you have permission to use a compatible labeled sales CSV. Put it at `data/train.csv`. The required columns are listed in the notebook, including the target `Item_Outlet_Sales`. No challenge dataset is bundled.
- **Heart:** Set `USE_DEMO = False` and place the official `processed.cleveland.data` file at `data/processed.cleveland.data`. You can alternatively supply `data/heart.csv` with the features listed in the notebook and a documented 0/1 `target`; this CSV takes precedence. The Cleveland import maps values 1–4 to 1 and leaves 0 as 0. Source: [Janosi et al., UCI Heart Disease](https://doi.org/10.24432/C52P4X), CC BY 4.0. Treat the notebook as an educational classification exercise, not a clinical tool.

## What to explain in an interview

- **BigMart:** Why compare against a median? How does average sales per product–outlet row differ from outlet revenue? A random row split doesn't test future periods or completely new outlets.
- **Heart:** Why split before tuning? How do false negatives differ from false positives? A historical dataset and a held-out split do not clinically validate a model.

No benchmark claim is made here. Record the dataset, its permissions, the chosen split and the resulting metrics if you run a real-data experiment.
