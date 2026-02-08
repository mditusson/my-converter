import streamlit as st

# --- Static Exchange Rates (for demonstration) ---
# In a real application, you'd fetch these from an API.
ex_rates = {
    "USD_to_EUR": 0.93, # 1 USD = 0.93 EUR (as of late 2023 / early 2024 approximation)
    "EUR_to_USD": 1.07  # 1 EUR = 1.07 USD (inverse of above, approximately)
}

# --- Streamlit App --- 
st.set_page_config(page_title="Currency Converter", layout="centered")

st.markdown("<h1 style='text-align: center; color: #4CAF50;'>💰 Конвертер Валют 💰</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align: center; color: #333;'>USD ↔️ EUR</h3>", unsafe_allow_html=True)

# Input amount
amount = st.number_input("Введите сумму:", min_value=0.01, value=10.0, step=0.01)

# Currency selection
conversion_type = st.radio(
    "Выберите направление конвертации:",
    ('USD в EUR', 'EUR в USD')
)

converted_amount = None

# Conversion logic on button click
if st.button("Рассчитать"): # Beautiful button
    if conversion_type == 'USD в EUR':
        converted_amount = amount * ex_rates["USD_to_EUR"]
        st.success(f"{amount:.2f} USD = **{converted_amount:.2f} EUR**")
    elif conversion_type == 'EUR в USD':
        converted_amount = amount * ex_rates["EUR_to_USD"]
        st.success(f"{amount:.2f} EUR = **{converted_amount:.2f} USD**")

st.markdown("""
<style>
.stButton>button {
    background-color: #008CBA; /* Blue */
    color: white;
    padding: 10px 24px;
    text-align: center;
    text-decoration: none;
    display: inline-block;
    font-size: 16px;
    margin: 4px 2px;
    cursor: pointer;
    border-radius: 8px;
    border: none;
}
.stButton>button:hover {
    background-color: #005f7a;
}
</style>
""", unsafe_allow_html=True)
