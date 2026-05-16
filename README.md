# AI Career Guidance System

A polished Flask web app that recommends student career paths using a hybrid approach:
machine learning plus explainable expert rules.

## Features

- Step-by-step career quiz with progress tracking
- 15 career paths, including AI/ML, cloud, cybersecurity, product, ESG, and prompt engineering
- Expanded synthetic dataset with 540 balanced training profiles
- RandomForest model using academic, categorical, and TF-IDF text features
- Top 5 recommendations with confidence scores
- Explanation for each match: strengths, skills to build, roadmap, and project ideas
- Print-friendly career report for classroom presentation

## Project Structure

```text
AI_Career_Guidance_System/
|-- app.py
|-- dataset.csv
|-- generate_dataset.py
|-- train_model.py
|-- requirements.txt
|-- README.md
|-- model/
|   |-- career_model.pkl
|-- templates/
|   |-- index.html
|   |-- result.html
|-- static/
|   |-- style.css
|   |-- script.js
```

## Quick Start

Requires Python 3.9+.

```bash
pip install -r requirements.txt
python generate_dataset.py
python train_model.py
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

## Model Notes

The training pipeline combines:

- `StandardScaler` for marks and CGPA
- `OneHotEncoder` for stream and personality
- `TfidfVectorizer` for skills, tools, interests, industries, and preferences
- `RandomForestClassifier` for multi-class prediction

The final result blends ML probability with rule-based scoring so the system can still give useful recommendations even when the model file is missing.

## Customization

- Edit `generate_dataset.py` to add new roles or change the synthetic profile logic.
- Run `python generate_dataset.py` and `python train_model.py` after dataset changes.
- Edit `CAREER_INFO` in `app.py` to update descriptions, roadmap steps, and project ideas.

## Credit

Developed by Upendra Seervi for academic demonstration.
