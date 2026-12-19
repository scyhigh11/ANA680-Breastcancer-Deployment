# ANA 680 – Module 2 Assignment 2
## Breast Cancer Classification: Flask and Render CI/CD

This project deploys the XGBoost classifier selected in Module 1 (97.08% test accuracy). It is an academic demonstration, not medical software.

### Dataset and model

The original Wisconsin breast cancer dataset has 699 records. The 16 records containing missing values are removed. The sample ID is excluded, leaving nine 1–10 cytology measurements. The same stratified 75/25 split and XGBoost settings from Module 1 are used (random_state=42, eval_metric=logloss, n_jobs=1). The model is retrained on 512 records and evaluated on 171 records; the saved model is the evaluated training-set model.

- Accuracy: **97.08%** (166/171).
- Confusion matrix, actual rows and predicted columns, labels 2 and 4: `[[106, 5], [0, 60]]`.
- Internal labels 0 and 1 are mapped back to benign (2) and malignant (4) for display.
- Limitation: repeated sample IDs and duplicate records overlap across the row-level split. The reported score is educational and does not demonstrate clinical validity.

Dataset attribution: Wolberg, W. (1990). *Breast Cancer Wisconsin (Original)* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5HP4Z. Data were obtained from Dr. William H. Wolberg, University of Wisconsin Hospitals, Madison. The UCI dataset is licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). The raw numerical source is retained under the assignment's CSV filename.

Wolberg, W. H., & Mangasarian, O. L. (1990). Multisurface method of pattern separation for medical diagnosis applied to breast cytology. *Proceedings of the National Academy of Sciences, 87*(23), 9193–9196.

### 1. Run locally (Windows Anaconda Prompt)
Extract the project. Open Anaconda Prompt and change to the extracted project directory; these commands assume it is inside Downloads. Python 3.12 is recommended to match the CI and Render environment.

```bat
cd "%USERPROFILE%\Downloads\ANA680_BreastCancer_Render"
conda create -n ana680-deploy python=3.12 -y
conda activate ana680-deploy
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python train_model.py
python -m unittest discover -s tests -v
python app.py
```

Open http://localhost:5000 in a browser. Enter nine whole-number measurements, then click Run prediction. Test all 1s and all 10s. Use Ctrl+C to stop the local server. The committed pickle is already included, so retraining is optional for local use, but running the training script demonstrates reproducibility. Never open a pickle from an untrusted source. If a local package cannot install, confirm that Python 3.12 is active with `python --version`.

On macOS/Linux, use `python3.12 -m venv .venv` and `source .venv/bin/activate`; the subsequent Python commands are the same. On Linux x86-64 the CPU-only XGBoost wheel avoids unnecessary GPU dependencies on the server. Both wheels expose the same Python module and are pinned to version 3.1.3.


### 2. Publish this project to GitHub

The instructor's December 14 announcement authorizes Render as a comparable deployment platform. This project uses Render's free web service in place of Heroku while retaining Flask, XGBoost, the pickle model, automated testing, and GitHub Actions CD. The Procfile is included to satisfy the original file requirement; Render uses the equivalent start command directly.

1. Create an empty repository called `ANA680-BreastCancer-Deployment` at https://github.com/new. A public repo is easiest for grading, or grant the instructor access to a private repo. Do not initialize with a README if pushing existing files.
2. From the extracted project folder, run the following in Anaconda Prompt or Git Bash. Replace YOUR_USERNAME with your GitHub login. Git must be installed; authenticate securely when prompted.

```bash
git init -b main
git add .
git commit -m "Deploy breast cancer XGBoost classifier with Flask"
git remote add origin https://github.com/YOUR_USERNAME/ANA680-BreastCancer-Deployment.git
git push -u origin main
```

Confirm that `.github/workflows/deploy.yml`, `.python-version`, Procfile, requirements.txt, model, and other source files are present in the repo. The first CI run may pass tests but fail the deployment step because the Render hook is not yet configured; this is an expected setup condition, not a model error.

### 3. Create a free Render web service

1. Sign in at https://dashboard.render.com/ with GitHub; authorize repository access only as necessary.
2. Select **New → Web Service**, connect the GitHub repository, and choose the main branch.
3. Configure:
   - Language/runtime: Python 3
   - Root directory: leave blank (project files at repository root)
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn --workers 1 --bind 0.0.0.0:$PORT app:app`
   - Instance type: **Free**
   - Health check path: `/health` (in service settings if not prompted during creation)
4. Confirm that the plan is free before creating the service. Do not add databases, persistent disks, or paid resources. If asked to pay, contact Dr. Smith first.
5. Open the service's Settings. Set Auto-Deploy to Off to avoid duplicate builds, because GitHub Actions will trigger deployment itself. Its first build at creation may run before the workflow is configured.
6. Under Deploy → Deploy Hook, copy the secret hook URL. In GitHub repository Settings → Secrets and variables → Actions, create repository secret `RENDER_DEPLOY_HOOK_URL` and paste the hook there. Never share the hook in chat, screenshots, source code, or logs.
7. Return to GitHub Actions and select Run workflow on main, or rerun the previous failed run. Future pushes to main will automatically test the code and request a deployment of the tested commit only after passing tests.

### 4. Confirm the live application and submit

Check GitHub Actions for the test and deployment jobs. A successful deployment-hook request means Render accepted the request; it does not prove the app went live. Open Render's Events/Deploys page, wait until the deploy status is Live, and verify the deployed commit matches the GitHub run. Open the public service URL and test all 1s (benign) and all 10s (malignant). Check `/health`. Free services sleep after periods of inactivity, so allow time for the service to wake.

Submit:
- Your actual GitHub repo URL.
- Your actual Render app URL.
- A brief explanation: “Per the December 14 course announcement, I used Render as an alternative to Heroku. GitHub Actions tests the Flask application and triggers the deployment to Render after all tests pass. The app uses the retrained XGBoost pickle model and provides an accessible prediction form.”

Use actual URLs, not placeholders. Capture the successful GitHub Actions run, Render deployment status, and prediction output for your own evidence. If a problem occurs, submit the relevant logs (credentials redacted) and the actions taken to troubleshoot as requested by the assignment.

### Local verification and troubleshooting

Python 3.12, scikit-learn 1.8.0, XGBoost 3.1.3. All six local tests passed, along with Gunicorn HTTP checks for both predictions. Remote deployment has not yet been verified. Render and GitHub account setup is required.

- Missing hook secret: create `RENDER_DEPLOY_HOOK_URL` in GitHub Actions repository secrets.
- HTTP 401/404: check whether the secret hook URL is current, service still exists, and commit is present in the connected repository. Do not print the hook.
- Build fails: check Python version, dependency pins, build command, and Render build logs.
- Service fails to start: check the committed pickle, start command, and Render runtime logs.
- Slow first request: wait for the free instance to wake.
- When finished, keep the free service accessible through grading and monitor usage. Contact the instructor before buying any services.

References:
- https://render.com/docs/deploy-flask
- https://render.com/docs/deploy-hooks
- https://render.com/docs/free
- https://render.com/docs/python-version
