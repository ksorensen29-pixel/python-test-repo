import streamlit as st
import random

st.title("Roulette")
Tokens = 100
number = 0
Playerbet = 0
Playernumber = 0
st.write(Tokens)
# Roulette numbers and colors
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
Playerbetroll = st.text_input("Insert bet")
if Playerbetroll:
    Playerbet = int(Playerbetroll)
Playerroll = st.text_input("Insert number")
if Playerroll:
   Playernumber = int(Playerroll)
st.write(roulette)


if st.button("Spin"):
    number = random.choice(list(roulette.keys()))
    color = roulette[number]

if number == Playernumber:
    Tokens = Tokens + Playerbet
    st.write(Tokens)
if number != Playernumber:
    Tokens = Tokens - Playerbet
    st.write(Tokens)

    st.subheader(f"Result: {number}")
    st.write(f"Color: {color}")

