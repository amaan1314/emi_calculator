import streamlit as st
import math

# Page configuration
st.set_page_config(page_title="Loan EMI Calculator", page_icon="💰")

# Title
st.title("💰 Loan EMI Calculator")

# Inputs
loan_amount = st.number_input("Enter Loan Amount (₹)", min_value=0.0, step=1000.0)
interest_rate = st.slider("Annual Interest Rate (%)", 1.0, 20.0, 10.0)
loan_tenure = st.slider("Loan Tenure (Years)", 1, 30, 5)

# EMI Calculation
monthly_rate = (interest_rate / 100) / 12
num_payments = loan_tenure * 12

if loan_amount > 0:
    emi = loan_amount * monthly_rate * (math.pow(1 + monthly_rate, num_payments)) / (math.pow(1 + monthly_rate, num_payments) - 1)
    total_payment = emi * num_payments
    total_interest = total_payment - loan_amount

    # Display Results
    st.write(f"📌 **Monthly EMI:** ₹{emi:,.2f}")
    st.write(f"📌 **Total Interest:** ₹{total_interest:,.2f}")
    st.write(f"📌 **Total Payment (Principal + Interest):** ₹{total_payment:,.2f}")
    st.success("Calculation Complete ✅")
else:
    st.warning("Please enter a valid loan amount.")
