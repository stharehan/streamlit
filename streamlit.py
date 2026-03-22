import streamlit as st

st.title("ABC BANK")
st.header("Calculate Simple interest: ")
# st.code("print("Hello World ")")
st.write("You can calculate interest in loan amount ")


col_1, col_2, col_3, col_4 = st.columns(4)
user_name = col_1.text_input("Enter your name ")
principle = col_2.number_input("Enter principle Amount", step=1000, min_value=1000)
rate = col_1.number_input("Enter interest rate", step=0.1)
time = col_2.number_input("Enter rate of interest(In Years)", step=1)
simple_interest = (principle * time * rate) / 100
aggreed = st.checkbox("i agree to terms and conditons")


if aggreed:
    clicked = st.button("Calculate Interest")
    if clicked:
        simple_interest = (principle * time * rate) / 100
        st.write(f"Your  interest rate is {simple_interest}")


st.write(f"{user_name} You have to pay interest of Rs {simple_interest}")
user_dob = st.date_input("Enter your dob", min_value="1990-01-01")
feed_back = st.feedback("stars")
print(feed_back)
