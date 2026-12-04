# Machine Learning Prediction Apps

A multi-model Machine Learning web application repository featuring  independent classification pipelines built with Scikit-Learn and deployed separately on Streamlit Community Cloud.

---

## 🚀 Live Demos

| Application | Description | Live Link |
| :--- | :--- | :--- |
| **🎓 Student Shortlisting App** | Predicts whether a candidate will be shortlisted based on academic and profile metrics. | [Launch Student Shortlist App](https://shortlist-student-bn3qmdsc9ojrakzhawgfnr.streamlit.app/) |
| **🏦 Bank Loan Prediction App** | Predicts loan approval eligibility based on applicant financial and credit attributes. | [Launch Bank Loan App](https://bank-loan-my7qzeronxfqn3ttjsduuc.streamlit.app/) |
| **🚗 Car Price Prediction App** | Predicts used car prices (in Lakhs) using Multiple Linear Regression based on car age, kilometers driven, and mileage. | [Launch Car Price App](https://ml-prediction-apps-hrywrdj7dwhabxvpjgrnfb.streamlit.app/) |
| **⚡ Electricity Bill Prediction App** | Predicts monthly electricity bills using Polynomial Regression (`degree=2`) based on household occupants, units consumed, and number of appliances. | [Launch Electricity Bill App](https://electricity-bill-2cctzfturfuipgnmxp84zh.streamlit.app/) |
| **🍦 Ice Cream Sales Prediction App** | Predicts ice cream sales using Polynomial Regression (`degree=2`) based on ambient temperature and advertisement spend/count. | [Launch Ice Cream Sales App](https://icecream-sales-fkfktphbzxwykwr8slqypr.streamlit.app/) |

---

## 🛠️ Tech Stack

* **Language:** Python 3.9+
* - **Machine Learning:** Scikit-Learn (`LogisticRegression`, `StandardScaler`, `Pipeline`, `LinearRegression`, `PolynomialFeatures`)
* **Data Manipulation:** Pandas
* **Model Serialization:** Joblib
* **Web Framework & Deployment:** Streamlit, Streamlit Community Cloud

---

## 📁 Repository Structure

```text
ml-prediction-apps/
├── student_shortlist/
│   ├── app.py
│   └── student_shortlist_model.pkl
├── bank_loan/
│   ├── app.py
│   └── bank_loan_model.pkl
├── car_price/
│   ├── app.py                      # Streamlit UI & inference logic for Car Price Prediction
│   └── car_price_model.pkl
├── electricity_bill/
│   ├── app.py                      # Streamlit UI & inference logic for Electricity Bill Prediction
│   └── electricity_bill_model.pkl  # Trained Polynomial Regression pipeline (degree=2)
├── icecream_sales/
│   ├── app.py                      # Streamlit UI & inference logic for Ice Cream Sales Prediction
│   └── icecream_sales_model.pkl    # Trained Polynomial Regression pipeline (degree=2)        # Trained Scikit-Learn regression pipeline
├── requirements.txt
└── README.md
