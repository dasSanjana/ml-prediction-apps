# Machine Learning Prediction Apps

A multi-model Machine Learning web application repository featuring  independent classification pipelines built with Scikit-Learn and deployed separately on Streamlit Community Cloud[cite: 1, 2].

---

## 🚀 Live Demos

| Application | Description | Live Link |
| :--- | :--- | :--- |
| **🎓 Student Shortlisting App** | Predicts whether a candidate will be shortlisted based on academic and profile metrics. | [Launch Student Shortlist App](https://shortlist-student-bn3qmdsc9ojrakzhawgfnr.streamlit.app/) |
| **🏦 Bank Loan Prediction App** | Predicts loan approval eligibility based on applicant financial and credit attributes. | [Launch Bank Loan App](https://bank-loan-my7qzeronxfqn3ttjsduuc.streamlit.app/) |
| **🚗 Car Price Prediction App** | Estimates used car resale prices based on vehicle specs, mileage, and ownership history. | [Launch Car Price App](https://ml-prediction-apps-hrywrdj7dwhabxvpjgrnfb.streamlit.app/) |

---

## 🛠️ Tech Stack

* **Language:** Python 3.9+
* **Machine Learning:** Scikit-Learn (`LogisticRegression`, `StandardScaler`, `Pipeline`,`LinearRegression`)
* **Data Manipulation:** Pandas[cite: 1]
* **Model Serialization:** Joblib[cite: 1]
* **Web Framework & Deployment:** Streamlit, Streamlit Community Cloud[cite: 1]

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
│   └── car_price_model.pkl         # Trained Scikit-Learn regression pipeline
├── requirements.txt
└── README.md
