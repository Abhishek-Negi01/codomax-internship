# AI & ML Internship — Codomax Digital Solutions

## Internship Details

|                   |                                                                         |
| ----------------- | ----------------------------------------------------------------------- |
| **Intern**        | Abhishek Negi                                                           |
| **Position**      | AI & ML Intern                                                          |
| **Organization**  | Codomax Digital Solutions                                               |
| **Mode**          | Remote                                                                  |
| **Duration**      | 21 July 2026 – 5 August 2026 (2 weeks)                                  |
| **Stipend**       | Unpaid; performance-based stipend possible on successful completion     |
| **Fees**          | 100% free — no registration or training fees                            |
| **Certification** | Internship Completion Certificate on successful completion of all tasks |

This repository documents the day-wise tasks, code, and outcomes completed during the internship.

## Repository Structure

```
├── AI_ML_DS_Internship_Day1_to_11.ipynb   # Notebook covering Day 1–11 tasks
├── data/
│   ├── student_scores.csv                 # Raw dataset (with missing values & duplicates)
│   └── student_scores_clean.csv           # Cleaned dataset (output of Day 5)
├── models/
│   └── linear_regression_model.joblib     # Trained Linear Regression model (Day 8)
└── README.md
```

## Progress Log

| Day | Focus                                                                                                 | Status  |
| --- | ----------------------------------------------------------------------------------------------------- | ------- |
| 1   | Environment setup (Python, VS Code, Jupyter, Git), AI/ML/DS basics, GitHub repo, first Python program | Done    |
| 2   | Python basics — variables, data types, operators, loops, functions                                    | Done    |
| 3   | NumPy — arrays, indexing, mathematical operations                                                     | Done    |
| 4   | Pandas — loading and exploring the student score dataset                                              | Done    |
| 5   | Data cleaning — missing values, duplicates, dataset statistics                                        | Done    |
| 6   | Data visualization — scatter, bar, and line charts with Matplotlib                                    | Done    |
| 7   | ML basics — supervised learning, train-test split, Linear Regression concepts                         | Done    |
| 8   | Building the model — Linear Regression trained with Scikit-learn                                      | Done    |
| 9   | Prediction — predicting scores from study hours                                                       | Done    |
| 10  | Model evaluation — MAE, MSE, R² Score                                                                 | Done    |
| 11  | Prediction app — simple study-hours-to-score prediction program                                       | Done    |
| 12  | Consolidated Day 1–11 notebook, dataset, and trained model finalized                                  | Done    |
| 13  | Branch review and merge into `main`                                                                   | Done    |
| 14  | Screenshots / supporting documentation (to be added if required)                                      | Planned |

## How to Run

1. Clone the repository and navigate into it.
2. Install the required packages:
   ```bash
   pip install pandas numpy matplotlib scikit-learn joblib jupyter
   ```
3. Launch Jupyter and open the notebook:
   ```bash
   jupyter notebook notebook.ipynb
   ```
4. Run all cells from top to bottom — the notebook loads the dataset, cleans it, visualizes it, trains the Linear Regression model, evaluates it, and runs the prediction app, in order.

## Tech Stack

- **Python 3**
- **NumPy** & **Pandas** — data handling
- **Matplotlib** — visualization
- **Scikit-learn** — Linear Regression modeling and evaluation
- **Joblib** — model persistence
- **Jupyter Notebook** — development environment

## Notes

- The dataset (`student_scores.csv`) is a synthetic dataset generated for this internship, intentionally containing a few missing values and duplicate rows so that the Day 5 cleaning tasks reflect real-world data issues.
- This branch (Day 13) consolidates and finalizes the work from the previous branch (Day 12) ahead of merging into `main`.
