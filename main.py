import random
import streamlit as st

st.title("The Awesome Number Generator")

if st.button("Generate Number"):
    st.write(random.randint(1, 10))