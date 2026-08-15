import streamlit as st
import pandas as pd

st.title("Thai Entertainment Content Analyser")

preloaded_shows = ["-- Select a show --", "Show A (Traditional)", "Show B (BL)"]

selected_show = st.selectbox("Choose a show with existing data:", preloaded_shows)

new_show = st.text_input("Or type a new show to analyze:")

if selected_show != "-- Select a show --":
    st.subheader(f"Results for: {selected_show}")
    st.info("No real data connected yet — this is where analysis will go.")
elif new_show:
    st.subheader(f"Fetching data for: {new_show}")
    st.warning("Live data fetching isn't connected yet.")
    


st.divider()
st.subheader("Sample chart (placeholder data)")

example_data = pd.DataFrame({
    "Category": ["Story/Plot", "Acting", "Chemistry/Ship", "Fandom Activity"],
    "Percentage": [35, 20, 30, 15]
})

st.bar_chart(example_data.set_index("Category"))