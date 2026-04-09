import streamlit as st
import webbrowser



st.set_page_config(layout="wide")

st.markdown("""
<style>
.big-font {
    font-size:300px !important;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="big-font">bronny james gallery</p>', unsafe_allow_html=True)

st.image("/Users/ksorensen29/Downloads/2526_PlayerImage_Bronny_1920x2304.jpg", caption="strangely blackened photo")
st.image("/Users/ksorensen29/Downloads/0fffab8d83e617157a855d22bfc9287a.jpg", caption="bron james")
st.image("/Users/ksorensen29/Downloads/images.png", caption="where bron is stuck")
st.image("/Users/ksorensen29/Downloads/2ad0477fe138e70f8823b6da4050522d.jpg")
st.image("/Users/ksorensen29/Downloads/images (1).jpeg")
st.image("/Users/ksorensen29/Downloads/hq720.jpg")
st.image("/Users/ksorensen29/Downloads/images (2).jpeg")
st.image("/Users/ksorensen29/Downloads/21f1a0dc9cb70f230837885c3abd7987.jpg", caption="bronny in pajamas")
st.image("/Users/ksorensen29/Downloads/b1ca19f6dadee0495301a1f33ad0c60f.jpg", caption="Bronny and woman")
brontrap = st.slider("How much do you like bronny", min_value=1, max_value=10, value=5)
if brontrap == 1:
    st.logout()
lebrontrap =lebrontrap = st.slider("how muh do you like lebron?",min_value=1 ,max_value=10, value=5)
if lebrontrap == 10:
    webbrowser.open_new_tab("https://www.lebronjames.com/")
st.image("/Users/ksorensen29/Downloads/Sporting-Scene-Bronny-James.jpg")
import streamlit as st
import random

st.set_page_config(page_title="Roulette Table", layout="centered")

st.title("🎰 Roulette Table")

# European roulette numbers (0–36)
numbers = list(range(37))

# Color mapping
red_numbers = {1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36}
black_numbers = set(numbers) - red_numbers - {0}

# Function to get color
def get_color(n):
    if n == 0:
        return "green"
    elif n in red_numbers:
        return "red"
    else:
        return "black"

# Spin button
if st.button("Spin the wheel"):
    result = random.choice(numbers)
    color = get_color(result)
    st.markdown(f"## Result: {result}")
    st.markdown(f"### Color: :{color}[{color.upper()}]")

st.divider()

st.subheader("Roulette Table Layout")

# Display table (3 columns like real roulette)
cols = st.columns(3)

for i, num in enumerate(numbers[1:]):
    col = cols[i % 3]
    color = get_color(num)
    with col:
        st.markdown(f"<div style='text-align:center; padding:10px; background-color:{color}; color:white; margin:3px; border-radius:5px;'>\n                        {num}\n                    </div>", unsafe_allow_html=True)

# Zero separately
st.markdown("---")
st.markdown("### Zero")
st.markdown("<div style='text-align:center; padding:15px; background-color:green; color:white; border-radius:5px;'>0</div>", unsafe_allow_html=True)

st.divider()

st.caption("Simple Streamlit roulette demo")
