# 💧 Water Quality Classification

## Project Overview

This project uses machine learning algorithms to predict water potability based on nine physicochemical water quality parameters.

Eight classification models were trained and compared. Random Forest Classifier achieved the highest Macro F1 Score and was selected for deployment.

## Dataset

- Source: [Kaggle — Water Quality](https://www.kaggle.com/datasets/adityakadiwal/water-potability)
- Total samples: 3,276
- Input features: 9
- Target variable: Potability
  - 0: Not Potable
  - 1: Potable

## Project Workflow

- Exploratory Data Analysis (EDA)
- Missing Value Imputation
- Feature Scaling
- Class Weight Balancing
- Machine Learning Classification
- Model Evaluation and Selection
- Streamlit Application Development

## Machine Learning Models

- Logistic Regression
- K-Nearest Neighbors
- Decision Tree
- Random Forest
- AdaBoost
- Gradient Boosting
- Multinomial Naive Bayes
- Bernoulli Naive Bayes

## Best Model Performance

**Random Forest Classifier**

| Metric | Score |
|---|---:|
| Accuracy | 65.55% |
| Precision (Macro) | 63.28% |
| Recall (Macro) | 61.55% |
| F1 Score (Macro) | 61.70% |

## Technologies Used

Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, Pickle and Streamlit.

## Application Preview

![Water Quality Classification](prediction.png)

## Run the Application

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Disclaimer

This project is intended for educational purposes only. Model predictions cannot replace professional laboratory testing or certify drinking water safety.

## Author

**Önder Coşkun**

Data Scientist | Machine Learning