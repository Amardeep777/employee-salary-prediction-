import streamlit as st
import joblib
import  numpy as np

st.title("salary Prediction App")
st.divider()
st.write("with this app, you can get estimation for the salries of the company employee")
years= st.number_input("Enter the year at company",value=1,step=1,min_value=0)
jobrate=st.number_input("Enter the job rate",value=3.5, step=0.5, min_value=0.0)
x=[years,jobrate]
# model=joblib.load("linearmodel.pkl")
model = joblib.load(r"C:\Users\lenovo\OneDrive\Desktop\IBM project\vid\linearmodel.pkl")

st.divider()
predict=st.button("press the button for salary prediction")
st.divider()
if predict:
    st.balloons()
    x1=np.array([x])
    prediction=model.predict(x1)[0]
    st.write(f"salary prediction is {prediction:,.2f}")
else:
    
    st.write("please press the button for app to make the prediction")
