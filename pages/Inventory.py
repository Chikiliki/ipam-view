import streamlit as st
import pandas as pd
from datetime import date

from src.database import (
    insert_inventory,
    get_inventory,
    delete_product,
    update_stock
)

st.title("📦 Inventory Management")

# ==============================
# ADD PRODUCT
# ==============================

st.subheader("Add New Product")

product = st.text_input("Product Name")

sales = st.number_input(
    "Sales",
    min_value=0,
    value=0
)

stock = st.number_input(
    "Stock",
    min_value=0,
    value=0
)

inventory_date = st.date_input(
    "Date",
    value=date.today()
)

if st.button("Add Product"):

    if product.strip() == "":
        st.error("Please enter a product name.")
    else:
        insert_inventory(
            product,
            int(sales),
            int(stock),
            str(inventory_date)
        )

        st.success("Product added successfully!")
        st.rerun()

# ==============================
# INVENTORY TABLE
# ==============================

st.divider()

st.subheader("Current Inventory")

inventory = get_inventory()

if inventory:

    df = pd.DataFrame(
        inventory,
        columns=[
            "ID",
            "Product",
            "Sales",
            "Stock",
            "Date"
        ]
    )

    # ==============================
    # SEARCH INVENTORY
    # ==============================

    st.subheader("Search Inventory")

    search_product = st.text_input("Search by Product Name")

    if search_product:
        df = df[
            df["Product"].str.contains(
                search_product,
                case=False,
                na=False
            )
        ]

    st.dataframe(df, use_container_width=True)

    # ==============================
    # UPDATE STOCK
    # ==============================

    st.divider()

    st.subheader("Update Stock")

    update_id = st.number_input(
        "Product ID to Update",
        min_value=1,
        step=1,
        key="update_id"
    )

    new_stock = st.number_input(
        "New Stock Quantity",
        min_value=0,
        step=1,
        key="new_stock"
    )

    if st.button("Update Stock"):

        update_stock(
            int(update_id),
            int(new_stock)
        )

        st.success("Stock updated successfully!")
        st.rerun()

    # ==============================
    # DELETE PRODUCT
    # ==============================

    st.divider()

    st.subheader("Delete Product")

    delete_id = st.number_input(
        "Product ID to Delete",
        min_value=1,
        step=1,
        key="delete_id"
    )

    if st.button("Delete Product"):

        delete_product(int(delete_id))

        st.success("Product deleted successfully!")
        st.rerun()

else:

    st.info("No products available. Add a product above.")