import streamlit as st
import pandas as pd

from src.database import get_inventory

st.title("📄 Reports")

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

    st.subheader("Inventory Report")
    st.dataframe(df, use_container_width=True)

    inventory_value = (df["Unit Price"] * df["Stock"]).sum()
    low_stock = df[df["Stock"] <= df["Reorder Level"]]

    st.subheader("Summary")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Products", len(df))
    col2.metric("Total Sales", int(df["Sales"].sum()))
    col3.metric("Total Stock", int(df["Stock"].sum()))
    col4.metric("Inventory Value", round(inventory_value, 2))

    st.subheader("Low Stock Report")

    if not low_stock.empty:
        st.dataframe(
            low_stock[["Product", "Category", "Stock", "Reorder Level"]],
            use_container_width=True
        )
    else:
        st.success("No low stock items.")

    csv = df.to_csv(index=False)

    st.download_button(
        label="Download Full Inventory Report",
        data=csv,
        file_name="inventory_report.csv",
        mime="text/csv"
    )

else:
    st.info("No inventory records available for reporting.")