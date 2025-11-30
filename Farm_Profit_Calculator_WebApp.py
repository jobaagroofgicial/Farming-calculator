
# Farm Profit Calculator - Mobile Friendly Streamlit Web App
import streamlit as st
import pandas as pd

st.set_page_config(page_title='ফসল লাভ ক্যালকুলেটর', layout='centered')
st.title("ফসল লাভ ক্যালকুলেটর - মোবাইল ফ্রেন্ডলি")

num_crops = st.number_input("ফসলের সংখ্যা", min_value=1, step=1)

data = []
for i in range(num_crops):
    st.subheader(f"ফসল {i+1}")
    crop_name = st.text_input(f"ফসলের নাম {i+1}", key=f"name{i}")
    area = st.number_input(f"জমির আয়তন (বিঘা/কাঠা) {i+1}", min_value=0.0, key=f"area{i}")
    seed_cost = st.number_input(f"বীজের খরচ (টাকা) {i+1}", min_value=0.0, key=f"seed{i}")
    fertilizer_cost = st.number_input(f"সার/উর্বরক খরচ (টাকা) {i+1}", min_value=0.0, key=f"fert{i}")
    pesticide_cost = st.number_input(f"কীটনাশক/রোগ প্রতিরোধ খরচ (টাকা) {i+1}", min_value=0.0, key=f"pest{i}")
    labor_cost = st.number_input(f"শ্রমিক খরচ (টাকা) {i+1}", min_value=0.0, key=f"labor{i}")
    other_cost = st.number_input(f"অন্যান্য খরচ (টাকা) {i+1}", min_value=0.0, key=f"other{i}")
    production = st.number_input(f"উৎপাদন (কেজি) {i+1}", min_value=0.0, key=f"prod{i}")
    price_per_kg = st.number_input(f"বাজারদর (প্রতি কেজি) {i+1}", min_value=0.0, key=f"price{i}")
    
    total_cost = seed_cost + fertilizer_cost + pesticide_cost + labor_cost + other_cost
    total_income = production * price_per_kg
    profit = total_income - total_cost
    
    data.append({
        "ফসল": crop_name,
        "মোট খরচ": total_cost,
        "মোট আয়": total_income,
        "লাভ/ক্ষতি": profit
    })

if data:
    st.subheader("ফসলের লাভ/ক্ষতি সারসংক্ষেপ")
    df = pd.DataFrame(data)
    st.dataframe(df)
    st.write("মোট লাভ/ক্ষতি:", df["লাভ/ক্ষতি"].sum())
