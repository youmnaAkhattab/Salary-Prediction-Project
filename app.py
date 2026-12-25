import streamlit as st
from model.predict import inference, load_bundle

st.set_page_config(page_title="Salary Prediction", page_icon="💰")
bundle = load_bundle()
options = bundle["options"]

st.title("💰 Salary Prediction")
st.write("Estimate an employee's annual salary.")

age = st.number_input("Age", 18, 65, 30)
experience = st.number_input("Years of Experience", 0, 45, 5)
gender = st.selectbox("Gender", options["Gender"])
education = st.selectbox("Education Level", options["Education Level"])
job = st.selectbox("Job Title", options["Job Title"])
country = st.selectbox("Country", options["Country"])

if st.button("Predict"):
    if age - experience < 18:
        st.error("Age minus experience must be at least 18.")
    else:
        data = {
            "Age": age,
            "Gender": gender,
            "Education Level": education,
            "Job Title": job,
            "Years of Experience": experience,
            "Country": country,
        }
        salary = inference(data)
        st.success(f"Predicted salary: ${salary:,.0f}")
        st.write(f"Average error: about ${bundle['mae']:,.0f}")