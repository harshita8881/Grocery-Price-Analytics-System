import streamlit as st
import pandas as pd
from database import init_db, insert_purchases, get_purchases
from ocr_reader import extract_text
from receipt_parser import parse_receipt_text

st.set_page_config(page_title="Personal Inflation Tracker", page_icon="🛒", layout="wide")
st.title("🛒 Personal Grocery Price & Inflation Tracker")
st.write("Track grocery prices from receipts and explore how your personal basket changes over time.")

init_db()

tab1, tab2 = st.tabs(["Upload receipt", "Purchase history"])

with tab1:
    uploaded = st.file_uploader("Upload a receipt image", type=["png", "jpg", "jpeg"])
    if uploaded:
        temp_path = "uploaded_receipt." + uploaded.name.rsplit(".", 1)[-1].lower()
        with open(temp_path, "wb") as f:
            f.write(uploaded.getbuffer())
        if st.button("Read receipt"):
            text = extract_text(temp_path)
            st.text_area("OCR text (review before parsing)", text, height=180)
            parsed = parse_receipt_text(text)
            if parsed:
                df = pd.DataFrame(parsed)
                st.dataframe(df, use_container_width=True)
                if st.button("Save extracted purchases"):
                    insert_purchases(df.to_dict("records"))
                    st.success(f"Saved {len(df)} purchase(s).")
            else:
                st.warning("No product-price pairs were detected. You can improve the parser or enter data manually.")

with tab2:
    records = get_purchases()
    if records:
        df = pd.DataFrame(records, columns=["id", "product", "price", "currency", "store", "purchase_date", "created_at"])
        st.dataframe(df, use_container_width=True)
        st.metric("Purchase records", len(df))
        st.caption("Personal inflation requires comparable products measured over multiple purchase dates.")
    else:
        st.info("No purchases saved yet. Upload a receipt to get started.")
