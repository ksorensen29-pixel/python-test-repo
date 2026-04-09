import streamlit as st
import random
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background-image: url("https://i.fbcd.co/products/original/56e4c2a9e88d7ef2f62d3bebdfd2e01fe9eef18152219ffc742c7c6997ca372b.jpg");
    background-size: cover;
}
</style>
""", unsafe_allow_html=True)

st.title("Roulette")

if "tokens" not in st.session_state:
    st.session_state.tokens = 100

if "result" not in st.session_state:
    st.session_state.result = None


roulette = {
    0: "green",
    1: "red", 2: "black", 3: "red", 4: "black", 5: "red",
    6: "black", 7: "red", 8: "black", 9: "red", 10: "black",
    11: "black", 12: "red", 13: "black", 14: "red", 15: "black",
    16: "red", 17: "black", 18: "red", 19: "red", 20: "black",
    21: "red", 22: "black", 23: "red", 24: "black", 25: "red",
    26: "black", 27: "red", 28: "black", 29: "black", 30: "red",
    31: "black", 32: "red", 33: "black", 34: "red", 35: "black",
    36: "red"
}

st.write("Tokens:", st.session_state.tokens)


Playerbet = st.number_input("Insert bet", min_value=1, step=1)
Playernumber = st.number_input("Insert number (0-36)", min_value=0, max_value=36, step=1)


if st.button("Spin"):
    number = random.choice(list(roulette.keys()))
    color = roulette[number]

    st.session_state.result = (number, color)


    if number == Playernumber:
        st.session_state.tokens += Playerbet
    else:
        st.session_state.tokens -= Playerbet

    
if st.session_state.result:
    number, color = st.session_state.result
    st.subheader(f"Result: {number}")
    st.write(f"Color: {color}")

st.write("Tokens:", st.session_state.tokens)
if number < 0:
    st.logout() 