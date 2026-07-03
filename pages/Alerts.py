import streamlit as st
import pandas as pd

from src.database import get_inventory

st.title("⚠️ Inventory Alerts")

inventory = get_inventory()

if inventory:
    df = pd.DataFrame(
        inventory,
        columns=[
            "ID",
            "Product",
            "Category",
            "Supplier",
            "Unit Price",
            "Sales",
            "Stock",
            "Reorder Level",
            "Date"
        ]
    )

    low_stock = df[df["Stock"] <= df["Reorder Level"]]
    out_of_stock = df[df["Stock"] == 0]

    st.subheader("Low Stock Products")

    if not low_stock.empty:
        st.warning("Some products have reached reorder level.")
        st.dataframe(
            low_stock[["Product", "Category", "Stock", "Reorder Level"]],
            use_container_width=True
        )
    else:
        st.success("No low stock products.")

    st.divider()

    st.subheader("Out of Stock Products")

    if not out_of_stock.empty:
        st.error("Some products are out of stock.")
        st.dataframe(
            out_of_stock[["Product", "Category", "Stock"]],
            use_container_width=True
        )
    else:
        st.success("No out-of-stock products.")

else:
    st.info("No inventory data available.")