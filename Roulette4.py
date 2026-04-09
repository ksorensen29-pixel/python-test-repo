import streamlit as st
import random


st.space(size="large")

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
if "history" not in st.session_state:
    st.session_state.history = []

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

if st.session_state.tokens <= 0:
    st.write("Game over")
    if st.button("Restart"):
        st.session_state.tokens = 100
        st.session_state.history = []
        st.session_state.result = None
    st.stop()

bet_amount = st.number_input("Bet amount", min_value=1, step=1)
bet_type = st.selectbox("Bet type", ["Number", "Color"])

selected_number = None
selected_color = None

if bet_type == "Number":
    selected_number = st.number_input("Number (0-36)", min_value=0, max_value=36, step=1)
else:
    selected_color = st.selectbox("Color", ["red", "black", "green"])

if st.button("Spin"):
    if bet_amount > st.session_state.tokens:
        st.write("Not enough tokens")
    else:
        number = random.choice(list(roulette.keys()))
        color = roulette[number]

        st.session_state.result = (number, color)
        win = False

        if bet_type == "Number":
            if number == selected_number:
                st.session_state.tokens += bet_amount * 35
                win = True
            else:
                st.session_state.tokens -= bet_amount

        else:
            if color == selected_color:
                if color == "green":
                    st.session_state.tokens += bet_amount * 14
                else:
                    st.session_state.tokens += bet_amount * 2
                win = True
            else:
                st.session_state.tokens -= bet_amount

        st.session_state.history.insert(0, f"{number} ({color})")

        if win:
            st.write("Win")
        else:
            st.write("Lose")

if st.session_state.result:
    number, color = st.session_state.result
    st.write("Result:", number)
    st.write("Color:", color)

if st.session_state.history:
    st.write("History:", ", ".join(st.session_state.history[:10]))

if st.button("Reset"):
    st.session_state.tokens = 100
    st.session_state.history = []
    st.session_state.result = None