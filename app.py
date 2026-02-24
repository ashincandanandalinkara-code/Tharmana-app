import streamlit as st
import pandas as pd
import plotly.express as px

# --- Google Sheet Link ---
# မင်းပေးထားတဲ့ Link ကို CSV format ပြောင်းပြီး ချိတ်ဆက်ထားပါတယ်
sheet_id = "1JEfpLCZp9TVOCbm6seGueUxVEfOONs2Z4kkI26atUDM"
sheet_url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=csv"

# --- Page Config ---
st.set_page_config(page_title="သာမဏေကျော် အပတ်စဉ်လေ့ကျင့်ခန်း", layout="wide")

# --- Load Data from Google Sheet ---
def load_data():
    try:
        return pd.read_csv(sheet_url)
    except:
        return pd.DataFrame(columns=['ဘွဲ့တော်', 'ကျောင်း', 'အတန်း', 'ရမှတ်', 'ရလဒ်'])

# --- Initialize Session State for Password ---
if 'admin_pw' not in st.session_state:
    st.session_state.admin_pw = "admin123"

# --- Title ---
st.title("📝 သာမဏေကျော် အပတ်စဉ်လေ့ကျင့်ခန်းစာမေးပွဲ မှတ်တမ်း")
st.markdown("---")

# --- Sidebar ---
menu = st.sidebar.selectbox("Menu ရွေးချယ်ပါ", ["အပတ်စဉ် အမှတ်စာရင်းများ", "အမှတ်သွင်းရန် (Admin)", "မေးခွန်းဟောင်းများ"])

df = load_data()

if menu == "အပတ်စဉ် အမှတ်စာရင်းများ":
    st.header("📊 စာမေးပွဲမှတ်တမ်းများနှင့် ဇယားများ")
    if df.empty:
        st.warning("မှတ်တမ်းများ မရှိသေးပါ။")
    else:
        col1, col2 = st.columns([1, 1])
        with col1:
            st.subheader("အမှတ်စာရင်း ဇယား")
            st.dataframe(df, use_container_width=True)
        with col2:
            st.subheader("ရမှတ် အခြေအနေ (Graph)")
            fig = px.bar(df, x='ဘွဲ့တော်', y='ရမှတ်', color='ရလဒ်')
            st.plotly_chart(fig, use_container_width=True)

elif menu == "အမှတ်သွင်းရန် (Admin)":
    password = st.sidebar.text_input("စကားဝှက် ရိုက်ထည့်ပါ", type="password")
    if password == st.session_state.admin_pw:
        st.success("Admin အဖြစ် ဝင်ရောက်ထားပါသည်။")
        
        # Google Sheet ကို တိုက်ရိုက်ပြင်ဖို့ Link ပေးထားခြင်း
        st.info("💡 အမှတ်များကို အောက်ပါ Google Sheet တွင် တိုက်ရိုက်ဖြည့်သွင်းနိုင်ပါသည်-")
        st.markdown(f"[👉 ဤနေရာကိုနှိပ်၍ အမှတ်များသွင်းရန်](https://docs.google.com/spreadsheets/d/{sheet_id}/edit)")
        
        st.warning("မှတ်ချက်: Google Sheet တွင် အမှတ်ဖြည့်ပြီးပါက App ကို Refresh လုပ်ပေးပါ။")