# ANA 680 – Machine Learning Deployment
## Breast Cancer Classification Using Flask and Render

National University  
Instructor: Dr. Daniel Smith  
Module 2 – Flask ML Deployment

## Project Overview

The purpose of this project is to deploy a machine learning model that classifies breast tumors as benign or malignant. XGBoost was selected because it achieved the highest classification accuracy among the models evaluated in the previous module.

Based on the instructor's December 14 announcement, Render was used as an alternative to Heroku. The application was deployed using Flask, GitHub Actions, and Render's free web service.

## Project URLs

- GitHub: https://github.com/scyhigh11/ANA680-Breastcancer-Deployment
- Live application: https://ana680-breastcancer-deployment.onrender.com

## Dataset and Model Performance

The Breast Cancer Wisconsin (Original) dataset was obtained from the UCI Machine Learning Repository.

- Original records: 699
- Records after cleaning: 683
- Training records: 512 (75%)
- Testing records: 171 (25%)
- Predictor variables: 9
- Classification algorithm: XGBoost
- Random state: 42
- Test accuracy: 97.08%

The sample identification column was excluded from training. Records containing missing values were removed.

### Confusion Matrix

| Actual / Predicted | Benign (2) | Malignant (4) |
|---|---:|---:|
| Benign (2) | 106 | 5 |
| Malignant (4) | 0 | 60 |

The trained model was saved as a pickle file in the model directory.

## Technologies Used

- Python 3.12
- Flask
- XGBoost
- Scikit-learn
- Pandas and NumPy
- HTML and CSS
- GitHub Actions
- Render
- Gunicorn

## Repository Files

| File or Directory | Purpose |
|---|---|
| app.py | Flask application and prediction processing |
| train_model.py | Data preparation and model training |
| schema.py | Input feature definitions |
| templates/index.html | User input form |
| static/style.css | Application styling |
| model/breast_cancer_model.pkl | Saved trained model |
| model/metrics.json | Model evaluation results |
| data/Breast_Cancer_Data.csv | Original dataset |
| requirements.txt | Python dependencies |
| Procfile | Application startup configuration |
| tests/test_app.py | Automated application tests |
| .github/workflows/deploy.yml | CI/CD pipeline |

## Running the Application Locally

Using Python 3.12, open a terminal in the project directory and create a virtual environment.

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```bash
.venv\Scripts\activate
```

Install the dependencies, train the model, run the tests, and start Flask:

```bash
python -m pip install -r requirements.txt
python train_model.py
python -m unittest discover -s tests -v
python app.py
```

Open http://localhost:5000 in a browser.

## CI/CD Pipeline

GitHub Actions automates the testing and deployment process. The workflow installs the required dependencies, tests the saved model and Flask application, and verifies model retraining.

After successful testing, the workflow uses the securely stored Render deployment hook to deploy the tested commit.

The deployment hook is stored as a GitHub Actions repository secret and is not included in the source code.

## Deployment Results

The initial Render deployment succeeded on December 19, 2026. GitHub Actions workflow run #2 subsequently completed successfully.

| Verification | Result |
|---|---|
| GitHub Actions testing job | Passed |
| GitHub Actions deployment job | Passed |
| Total workflow duration | 45 seconds |
| Render deployment triggered by hook | Successful |
| Render deployment duration | 57.5 seconds |
| Application status | Live |

Both prediction examples were tested using the live application.

| Sample Input | Expected Prediction | Actual Prediction |
|---|---|---|
| All nine features = 1 | Benign (Class 2) | Benign (Class 2) |
| All nine features = 10 | Malignant (Class 4) | Malignant (Class 4) |

## Troubleshooting

The initial GitHub Actions workflow failed before the Render deployment hook was configured. After adding the deployment hook as a GitHub repository secret, the workflow was run again successfully.

A Node.js deprecation warning was also displayed, but it did not prevent testing or deployment.

The application uses Render's free hosting plan. The first request after inactivity may take additional time while the server starts.

## Limitations

This project is an educational demonstration and is not intended for medical diagnosis. Repeated sample identifiers and duplicate records may overlap across the training and testing sets, which can affect the reported accuracy.

## References

Wolberg, W. (1990). Breast Cancer Wisconsin (Original) [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5HP4Z

Dataset license: Creative Commons Attribution 4.0 International.
https://creativecommons.org/licenses/by/4.0/

Render documentation:
https://render.com/docs/deploy-flask
https://render.com/docs/deploy-hooks

GitHub Actions documentation:
https://docs.github.com/en/actions
