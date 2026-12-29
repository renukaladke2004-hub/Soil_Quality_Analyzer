\# 🌱 Soil Quality Analyzer



An end-to-end \*\*data analysis and machine learning application\*\* that analyzes soil-test data, identifies soil parameter conditions, predicts fertility, and presents results through an interactive Streamlit dashboard.



\## 📌 Project Overview



The project focuses on analyzing soil-test data using \*\*Python, Pandas, and Scikit-learn\*\*.



The workflow includes:



\- Data cleaning and preprocessing

\- Exploratory Data Analysis (EDA)

\- Correlation and outlier analysis

\- Machine learning classification

\- Soil parameter interpretation

\- Input validation

\- Interactive Streamlit dashboard



The application analyzes values obtained from soil testing; it does not physically measure soil nutrients.



\## 📊 Dataset



The dataset contains \*\*880 observations and 12 input parameters\*\* after duplicate removal.



Parameters include:



`N, P, K, pH, EC, OC, S, Zn, Fe, Cu, Mn, B`



The target variable contains three fertility classes:



\- \*\*0 — Less Fertile\*\*

\- \*\*1 — Fertile\*\*

\- \*\*2 — Highly Fertile\*\*



The dataset was explored using descriptive statistics, class distribution, correlation analysis, and outlier analysis.



\## 🤖 Machine Learning



Multiple classification models were evaluated:



\- Logistic Regression

\- Decision Tree

\- Random Forest

\- Balanced Random Forest



The final model is a \*\*class-balanced Random Forest\*\*.



\### Test Performance



| Metric | Score |

|---|---:|

| Accuracy | 88.1% |

| Macro F1-score | 75.2% |

| Weighted F1-score | 88.0% |



Class balancing was used because the Highly Fertile class was underrepresented.



\## 🖥️ Streamlit Dashboard



The application supports:



\- Manual soil-value entry

\- CSV/XLSX soil-report upload

\- Missing-value validation

\- Non-numeric-value validation

\- Multiple-row validation

\- Fertility prediction

\- Prediction probabilities

\- Soil parameter interpretation

\- General management suggestions



\## 🛠️ Technologies



\- Python

\- Pandas

\- NumPy

\- Matplotlib

\- Seaborn

\- Scikit-learn

\- Joblib

\- Streamlit

\- Jupyter Notebook

\- Git \& GitHub



\## 📁 Project Structure



```text

Soil\_Quality\_Analyzer/

│

├── app.py

├── 01\_data\_cleaning.ipynb

├── README.md

├── requirements.txt

│

├── data/

│   └── cleaned\_soil\_data.csv

│

├── models/

│   ├── balanced\_random\_forest.pkl

│   └── feature\_names.pkl

│

└── src/

&#x20;   ├── analyze.py

&#x20;   ├── interpretation.py

&#x20;   └── recommendations.py

```



\## ▶️ Run Locally



Clone the repository:



```bash

git clone https://github.com/renukaladke2004-hub/Soil\_Quality\_Analyzer.git

```



Install dependencies:



```bash

pip install -r requirements.txt

```



Run the application:



```bash

streamlit run app.py

```



\## ⚠️ Limitations



\- The dataset has class imbalance, especially for the Highly Fertile class.

\- Model performance depends on the available training data.

\- The dataset has limited regional information.

\- Predictions should not replace professional soil testing or agricultural advice.



\## 🚀 Future Scope



\- Add larger and region-specific datasets

\- Improve minority-class representation

\- Add more interactive visualizations

\- Deploy the application publicly

\- Add explainable AI for model predictions



\## 👩‍💻 Author



\*\*Renuka Ladke\*\*  

B.Tech – Artificial Intelligence

