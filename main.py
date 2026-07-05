import streamlit as st
import langchain_helper

st.set_page_config(page_title="Restaurant Name Generator", page_icon="🍽️", layout="centered")

st.title("🍽️ Restaurant Name Generator")
st.markdown("Pick a cuisine from the sidebar and get an AI-generated restaurant name with a curated menu!")

cuisine = st.sidebar.selectbox(
    "Pick a Cuisine",
    ("Indian", "Italian", "Mexican", "Arabic", "Chinese")
)

if st.sidebar.button("✨ Generate"):
    response = langchain_helper.generate_resturant_name_and_items(cuisine)

    st.header(f"🏠 {response['restaurant_name'].strip()}")

    st.divider()

    st.write("### 🍴 Menu Items")
    menu_items = response['menu_items'].strip().split(",")
    for item in menu_items:
        st.markdown(f"- {item.strip()}")
else:
    st.info("👈 Select a cuisine and click **Generate** to get started!")
