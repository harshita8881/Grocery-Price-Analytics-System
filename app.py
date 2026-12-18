import streamlit as st
import pandas as pd
from database import init_db, insert_purchases, get_purchases
from ocr_reader import extract_text
from receipt_parser import parse_receipt_text

st.set_page_config(page_title="Personal Inflation Tracker", page_icon="🛒", layout="wide")
st.title("🛒 Personal Grocery Price & Inflation Tracker")
st.write("Track grocery prices from receipts and explore how your personal basket changes over time.")

init_db()

# Store OCR text and parsed data across Streamlit reruns
if "ocr_text" not in st.session_state:
    st.session_state.ocr_text = ""

if "parsed_data" not in st.session_state:
    st.session_state.parsed_data = None

tab1, tab2 = st.tabs(["Upload receipt", "Purchase history"])

with tab1:
    uploaded = st.file_uploader("Upload a receipt image", type=["png", "jpg", "jpeg"])
    if uploaded:
        temp_path = "uploaded_receipt." + uploaded.name.rsplit(".", 1)[-1].lower()
        with open(temp_path, "wb") as f:
            f.write(uploaded.getbuffer())




        
        if st.button("Read receipt"):

          with st.spinner("Reading receipt..."):
           st.session_state.ocr_text = extract_text(temp_path)
        st.session_state.parsed_data = None

          
         # Display OCR text outside the Read receipt button condition
        if st.session_state.ocr_text:

             st.subheader("Review and correct OCR text")

             edited_text = st.text_area(
            "Edit the extracted text if necessary",
            key="ocr_text",
            height=200
    )
             if st.button("Process corrected text"):
                 parsed=parse_receipt_text(edited_text)

                 if parsed:
                     st.session_state.parsed_data=parsed
                     st.success("Reciept text processed successfully.")
                 else:
                     st.session_state.parsed_data=None
                     st.warning("No product-price pairs were detected. Please check the text or enter data manually.")
                      
                 



            
             if st.session_state.parsed_data:

                df = pd.DataFrame(st.session_state.parsed_data)

                st.subheader("Extracted Purchases")
                st.dataframe(df, use_container_width=True)

                if st.button("Save extracted purchases"):
                    insert_purchases(df.to_dict("records"))
                    st.success(f"Saved {len(df)} purchase(s).")


with tab2:
    records = get_purchases()
    if records:
        df = pd.DataFrame(records, columns=["id", "product", "price", "currency", "store", "purchase_date", "created_at"])
        st.dataframe(df, use_container_width=True)
        st.metric("Purchase records", len(df))
        st.caption("Personal inflation requires comparable products measured over multiple purchase dates.")
    else:
        st.info("No purchases saved yet. Upload a receipt to get started.")
