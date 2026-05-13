# Spam Ham Detection Project

Machine learning web application for classifying text messages as **spam** or **ham** using a FastAPI backend and a trained NLP model.

## Project links

- Repository: <https://github.com/omchaudhari602/Spam-Ham-Detection-Project>
- Author: **Om Chaudhari**

## Overview

The goal of this project is to detect whether a message is spam or legitimate (ham). It uses a machine learning pipeline to train, evaluate, and serve predictions through a web interface.

## Tech stack

- Python
- FastAPI
- Scikit-learn
- MongoDB Atlas
- Docker
- AWS (S3, EC2, ECR)
- GitHub Actions

## Repository structure

- `app.py` - FastAPI application entry point
- `src/` - Core application package
- `templates/` - HTML templates for the UI
- `static/` - CSS and image assets
- `artifacts/` - Saved models and pipeline outputs

## Prerequisites

Before running the project, make sure you have:

- Python 3.7 or later
- A MongoDB Atlas cluster
- Valid AWS credentials if you want to use the cloud storage / deployment components

## Setup

### 1) Clone the repository

```bash
git clone https://github.com/omchaudhari602/Spam-Ham-Detection-Project.git
cd Spam-Ham-Detection-Project
```

### 2) Create and activate a virtual environment

```bash
conda create --prefix venv python=3.7 -y
conda activate venv/
```

### 3) Install dependencies

```bash
pip install -r requirements.txt
```

### 4) Configure environment variables

Create a `.env` file in the project root and add the required variables:

```bash
MONGO_DB_URL=<your-mongodb-connection-string>
AWS_ACCESS_KEY_ID_ENV_KEY=<your-aws-access-key-id>
AWS_SECRET_ACCESS_KEY_ENV_KEY=<your-aws-secret-access-key>
```

> Note: the application reads `MONGO_DB_URL` from the environment.

## Run the application

Start the server with:

```bash
python app.py
```

The application will be available at:

- Home: <http://127.0.0.1:5001/>
- Train model: <http://127.0.0.1:5001/train>
- Prediction page: <http://127.0.0.1:5001/predict>

## Docker

If you prefer to run the project in Docker, build and launch the image with your credentials:

```bash
docker build \
	--build-arg AWS_ACCESS_KEY_ID=<AWS_ACCESS_KEY_ID> \
	--build-arg AWS_SECRET_ACCESS_KEY=<AWS_SECRET_ACCESS_KEY> \
	--build-arg AWS_DEFAULT_REGION=<AWS_DEFAULT_REGION> \
	--build-arg MONGODB_URL=<MONGODB_URL> \
	.
```

```bash
docker run -d -p 5001:5001 <IMAGE_NAME>
```

## Models used

- [MultinomialNB](https://scikit-learn.org/stable/modules/generated/sklearn.naive_bayes.MultinomialNB.html)
- [GaussianNB](https://scikit-learn.org/stable/modules/generated/sklearn.naive_bayes.GaussianNB.html)
- [SVC](https://scikit-learn.org/stable/modules/generated/sklearn.svm.SVC.html)

The final model is selected after hyperparameter tuning using `GridSearchCV`.

## Project components

The `src/` package contains the main machine learning workflow:

- Data ingestion
- Data validation
- Data transformation
- Model training
- Model evaluation
- Model pushing

The project also includes custom logging and exception handling to make debugging easier.

## License

This project is licensed under the **MIT License**. See the [`LICENSE`](./LICENSE) file for full details.
