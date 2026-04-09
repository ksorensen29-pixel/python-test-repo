import streamlit as st
import random
rouletteval = random.randint(1,36)
bettrueofalse = True
buttonoption = st.button("Spin the Wheel")
if buttonoption == True:
    rouletteval = random.randint(1,36)
winnings = 100
blacktrueredfalse = True
if rouletteval / 2 % 1:
    blacktrueredfalse = True
else:
    blacktrueredfalse = False
betvalue = st.text_input("Place your bet:")
print(betvalue)
intbetvalue = int(betvalue)
if intbetvalue / 2 % 1:
    bettrueofalse = True 
else:
    bettrueofalse = False
betamount = st.text_input("Place your bet amount")
intbetamount = int(betamount)
if intbetvalue == rouletteval:
    winnings = winnings + intbetamount * 2
elif blacktrueredfalse == bettrueofalse:
    winnings = winnings + intbetamount
else:
    winnings = winnings - intbetamount
