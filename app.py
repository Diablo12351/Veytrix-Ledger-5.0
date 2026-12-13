import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(
    page_title="Veytrix Ledger",
    page_icon="📒",
    layout="wide",
)

FIELDNAMES = [
    "date", "product", "quantity", "cost_per_unit",
    "selling_price_per_unit", "revenue", "expenses", "profit"
]

if "sales" not in st.session_state:
    st.session_state.sales = []

st.title("VEYTRIX LEDGER")
st.caption("Simple business record-keeping for small businesses")
st.info(
    "BETA TEST VERSION · Use fictional/sample business data only. "
    "Records are kept in your current browser session and are not "
    "permanently stored on a server."
)

sales = st.session_state.sales
df = pd.DataFrame(sales, columns=FIELDNAMES)

total_revenue = float(df["revenue"].sum()) if not df.empty else 0.0
total_expenses = float(df["expenses"].sum()) if not df.empty else 0.0
total_profit = float(df["profit"].sum()) if not df.empty else 0.0
total_units = int(df["quantity"].sum()) if not df.empty else 0
transaction_count = len(df)
profit_margin = (total_profit / total_revenue * 100) if total_revenue > 0 else 0.0

st.subheader("Business overview")
m1, m2, m3, m4 = st.columns(4)
m1.metric("Total revenue", f"GH₵{total_revenue:,.2f}")
m2.metric("Total expenses", f"GH₵{total_expenses:,.2f}")
m3.metric("Total profit", f"GH₵{total_profit:,.2f}")
m4.metric("Transactions", f"{transaction_count:,}")

st.caption(f"Units sold: {total_units:,} · Profit margin: {profit_margin:.2f}%")

tab_sale, tab_history, tab_report, tab_feedback = st.tabs(
    ["Record a sale", "Sales history", "Reports", "Tester feedback"]
)

with tab_sale:
    st.subheader("Record a new sale")
    with st.form("sale_form", clear_on_submit=True):
        product = st.text_input("Product or service name")
        c1, c2, c3 = st.columns(3)
        quantity = c1.number_input("Quantity sold", min_value=1, step=1, value=1)
        cost = c2.number_input("Cost per unit (GH₵)", min_value=0.0, step=0.5, format="%.2f")
        selling = c3.number_input("Selling price per unit (GH₵)", min_value=0.0, step=0.5, format="%.2f")
        submitted = st.form_submit_button("Save sale", type="primary", use_container_width=True)

    if submitted:
        if not product.strip():
            st.error("Product name cannot be empty.")
        else:
            revenue = int(quantity) * float(selling)
            expenses = int(quantity) * float(cost)
            profit = revenue - expenses
            sale = {
                "date": datetime.now().astimezone().isoformat(timespec="seconds"),
                "product": product.strip(),
                "quantity": int(quantity),
                "cost_per_unit": round(float(cost), 2),
                "selling_price_per_unit": round(float(selling), 2),
                "revenue": round(revenue, 2),
                "expenses": round(expenses, 2),
                "profit": round(profit, 2),
            }
            st.session_state.sales.append(sale)
            st.success(
                f"Sale saved. Revenue: GH₵{revenue:,.2f} · "
                f"Expenses: GH₵{expenses:,.2f} · Profit: GH₵{profit:,.2f}"
            )
            st.rerun()

with tab_history:
    st.subheader("Complete sales history")
    if df.empty:
        st.write("No sales recorded in this session yet.")
    else:
        display_df = df.copy()
        display_df["date"] = pd.to_datetime(display_df["date"], errors="coerce").dt.strftime("%Y-%m-%d %H:%M")
        st.dataframe(display_df, use_container_width=True, hide_index=True)
        csv_bytes = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            "Download sales as CSV",
            data=csv_bytes,
            file_name="veytrix_sales.csv",
            mime="text/csv",
        )

with tab_report:
    st.subheader("Session report")
    r1, r2, r3 = st.columns(3)
    r1.metric("Units sold", f"{total_units:,}")
    r2.metric("Profit margin", f"{profit_margin:.2f}%")
    r3.metric("Average sale revenue", f"GH₵{(total_revenue / transaction_count if transaction_count else 0):,.2f}")
    if not df.empty:
        st.bar_chart(df.groupby("product")[["revenue", "expenses", "profit"]].sum())
        st.write("Totals by product")
        st.dataframe(
            df.groupby("product")[["quantity", "revenue", "expenses", "profit"]]
              .sum().reset_index(),
            use_container_width=True,
            hide_index=True,
        )

with tab_feedback:
    st.subheader("Help us improve Veytrix Ledger")
    st.write("Please share feedback after trying the application.")
    with st.form("feedback_form"):
        ease = st.select_slider(
            "How easy was the application to use?",
            options=["Very difficult", "Difficult", "Okay", "Easy", "Very easy"],
            value="Okay",
        )
        useful = st.text_area("Which feature did you find most useful?")
        problem = st.text_area("Did you encounter any errors or confusing parts?")
        improvement = st.text_area("What would you improve or add?")
        would_use = st.radio(
            "Would you use this for a real business?",
            ["Yes", "Maybe", "No"],
            horizontal=True,
        )
        feedback_submitted = st.form_submit_button("Prepare feedback")
    if feedback_submitted:
        feedback_text = (
            "VEYTRIX LEDGER BETA FEEDBACK\n"
            f"Ease of use: {ease}\n"
            f"Most useful feature: {useful}\n"
            f"Errors/confusing parts: {problem}\n"
            f"Suggested improvements: {improvement}\n"
            f"Would use for a real business: {would_use}\n"
        )
        st.download_button(
            "Download feedback to send to the developer",
            data=feedback_text.encode("utf-8"),
            file_name="veytrix_beta_feedback.txt",
            mime="text/plain",
        )

st.divider()
st.caption("Veytrix Ledger · Own Your Future")
