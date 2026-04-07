import streamlit as st
import numpy as np
import joblib
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Microfinance Loan Analysis",
    layout="wide"
)

st.title(
    "Loan Profit and Repayment Analysis System"
)

st.write(
    "This system calculates profit based on repayment time and source of repayment."
)

# Load model
try:
    model = joblib.load(
        "model/random_forest_loan_model.pkl"
    )
except:
    model = None

col1, col2 = st.columns(2)

with col1:

    ApplicantIncome = st.number_input(
        "Applicant Income",
        min_value=0
    )

    # CoapplicantIncome = st.number_input(
    #     "Coapplicant Income",
    #     min_value=0
    # )

    LoanAmount = st.number_input(
        "Loan Amount",
        min_value=0
    )

    Loan_Amount_Term = st.number_input(
        "Loan Term",
        min_value=1
    )
    
    Business_Profit = st.number_input(
        "Profit From Loan Purpose",
        min_value=0
    )

with col2:

    Credit_History = st.selectbox(
        "Credit History",
        [0, 1]
    )

    Dependents = st.selectbox(
        "Dependents",
        [0, 1, 2, 3]
    )

   

    Payment_Status = st.selectbox(
        "Payment Status",
        ["On_Time", "Late"]
    )

# Feature Engineering

Total_Income = ApplicantIncome 

Loan_Income_Ratio = (

    LoanAmount / Total_Income

    if Total_Income != 0

    else 0

)

features = np.array([

    ApplicantIncome,
    # CoapplicantIncome,
    LoanAmount,
    Loan_Amount_Term,
    Credit_History,
    Dependents,
    Total_Income,
    Loan_Income_Ratio

]).reshape(1, -1)

# Business Logic Functions

def calculate_profit(

    profit,
    loan

):

    return profit - loan


def calculate_profit_percentage(

    profit_amount,
    loan

):

    if loan == 0:

        return 0

    return (

        profit_amount / loan

    ) * 100


def repayment_source(

    profit,
    loan

):

    if profit >= loan:

        return "Business Profit"

    else:

        return "Other Means"


def financial_status(

    payment_status,
    source,
    profit_amount

):

    if (

        payment_status == "On_Time"

        and source == "Business Profit"

        and profit_amount > 0

    ):

        return "High Profit"

    elif profit_amount > 0:

        return "Moderate Profit"

    else:

        return "Loss"


# Button

if st.button(
    "Analyze Loan"
):

    if model:

        prediction = model.predict(
            features
        )

        if prediction[0] == 1:

            st.success(
                "Loan Approved"
            )

        else:

            st.error(
                "Loan Rejected"
            )

    # Calculations

    profit_amount = calculate_profit(
        Business_Profit,
        LoanAmount
    )

    profit_percentage = calculate_profit_percentage(
        profit_amount,
        LoanAmount
    )

    source = repayment_source(
        Business_Profit,
        LoanAmount
    )

    status = financial_status(
        Payment_Status,
        source,
        profit_amount
    )

    # Results

    st.subheader(
        "Financial Analysis"
    )

    st.write(
        "Repayment Source:",
        source
    )

    st.write(
        "Profit Amount:",
        profit_amount
    )

    st.write(
        "Profit Percentage:",
        round(
            profit_percentage,
            2
        ),
        "%"
    )

    st.write(
        "Financial Status:",
        status
    )

    # Charts

    values = [

        LoanAmount,
        Business_Profit,
        profit_amount

    ]

    labels = [

        "Loan Amount",
        "Business Profit",
        "Net Profit"

    ]

    fig, ax = plt.subplots()

    ax.bar(
        labels,
        values
    )

    ax.set_title(
        "Loan vs Profit Analysis"
    )

    st.pyplot(fig)