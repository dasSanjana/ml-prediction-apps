# Machine Learning Prediction Apps

A multi-model Machine Learning web application repository featuring two independent classification pipelines—**Student Shortlisting Prediction** and **Bank Loan Approval Prediction**—built with Scikit-Learn and deployed separately on Streamlit Community Cloud[cite: 1, 2].

---

## 🚀 Live Demos

| Application | Description | Live Link |
| :--- | :--- | :--- |
| **🎓 Student Shortlisting App** | Predicts whether a candidate will be shortlisted based on academic and profile metrics. | [Launch Student Shortlist App](https://shortlist-student-bn3qmdsc9ojrakzhawgfnr.streamlit.app/) |
| **🏦 Bank Loan Prediction App** | Predicts loan approval eligibility based on applicant financial and credit attributes. | [Launch Bank Loan App](https://bank-loan-my7qzeronxfqn3ttjsduuc.streamlit.app/) |

---

## 🛠️ Tech Stack

* **Language:** Python 3.9+
* **Machine Learning:** Scikit-Learn (`LogisticRegression`, `StandardScaler`, `Pipeline`)
* **Data Manipulation:** Pandas[cite: 1]
* **Model Serialization:** Joblib[cite: 1]
* **Web Framework & Deployment:** Streamlit, Streamlit Community Cloud[cite: 1]

---

## 📁 Repository Structure

```text
├── student_shortlist/
│   ├── app.py                        # Streamlit UI & inference logic for Student Shortlisting
│   └── student_shortlist_model.pkl   # Trained Scikit-Learn pipeline
├── bank_loan/
│   ├── app.py                        # Streamlit UI & inference logic for Bank Loan Prediction
│   └── bank_loan_model.pkl           # Trained Scikit-Learn pipeline
├── requirements.txt                  # Shared project dependencies
└── README.md
