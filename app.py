import streamlit as st

st.set_page_config(
    page_title="KG to Pound Converter",
    page_icon="⚖️",
    layout="centered"
)

st.title("⚖️ KG to Pound Converter")
st.write("Convert Kilograms into Pounds easily.")

kg = st.number_input(
    "Enter Weight (KG)",
    min_value=0.0,
    step=0.5
)

if st.button("CONVERT"):
    pound = kg * 2.20462

    st.success(
        f"{kg} KG = {pound:.2f} Pounds"
    )

st.caption("1 KG = 2.20462 Pounds")