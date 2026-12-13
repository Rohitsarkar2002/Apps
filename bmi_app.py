
import streamlit as st
from openai import OpenAI

NVIDIA_API_KEY = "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"

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=NVIDIA_API_KEY
)

st.title("BMI Calculator")
st.subheader("Calculate your Body Mass Index (BMI)")

name = st.text_input("Enter your name")

st.markdown("Select your weight")
weight = st.slider("Weight (kg)", 30, 200, 70)

st.markdown("Select your height")
height = st.slider("Height (cm)", 100, 250, 170)

st.markdown("Select your age")
age = st.slider("Age (years)", 10, 100, 25)

st.markdown("Select your gender")
gender = st.radio("Gender", ("Male", "Female"))

# Calculate BMI Button
if st.button("Calculate BMI"):

    # Calculate BMI
    bmi = weight / ((height / 100) ** 2)

    st.header("Your BMI Result")
    st.write(f"Name: {name}")
    st.write(f"Your BMI is: {bmi:.2f}")

    # Create AI Prompt
    prompt = f"""
    With the following BMI {bmi:.2f},
    whose name is {name},
    whose gender is {gender},
    and age is {age},
    analyze as an expert nutritionist and
    give your analysis in less than 100 words.
    Provide general health guidance, not a diagnosis.
    """

    # Ask NVIDIA AI
    try:
        with st.spinner("AI is analyzing your BMI..."):

            response = client.chat.completions.create(
                model="nvidia/nemotron-3-ultra-550b-a55b",
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )

        # Display AI Response
        st.subheader("AI Nutritionist Analysis")
        st.write(response.choices[0].message.content)

    except Exception as e:
        st.error(f"Something went wrong: {e}")
