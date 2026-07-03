import streamlit as st
import pandas as pd

from src.database import get_inventory

st.title("📊 IPAM-VIEW Dashboard")
st.write("AI Predictive Analytics Dashboard for Inventory Management")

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

    total_products = len(df)
    total_sales = df["Sales"].sum()
    total_stock = df["Stock"].sum()
    low_stock_count = len(df[df["Stock"] <= df["Reorder Level"]])
    inventory_value = (df["Unit Price"] * df["Stock"]).sum()

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("📦 Products", total_products)
    col2.metric("💰 Total Sales", int(total_sales))
    col3.metric("📊 Stock", int(total_stock))
    col4.metric("⚠️ Low Stock", low_stock_count)
    col5.metric("💵 Inventory Value", round(inventory_value, 2))

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("Sales by Product")
        st.bar_chart(df, x="Product", y="Sales")

    with right:
        st.subheader("Stock by Product")
        st.bar_chart(df, x="Product", y="Stock")

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("🏆 Top Selling Products")

        top_products = df.sort_values(
            by="Sales",
            ascending=False
        ).head(5)

        st.dataframe(
            top_products[["Product", "Category", "Sales"]],
            use_container_width=True
        )

    with right:
        st.subheader("⚠️ Low Stock Items")

        low_stock = df[df["Stock"] <= df["Reorder Level"]]

        if not low_stock.empty:
            st.warning("Some products need restocking.")
            st.dataframe(
                low_stock[["Product", "Stock", "Reorder Level"]],
                use_container_width=True
            )
        else:
            st.success("No low stock items.")

    st.divider()

    st.subheader("🤖 AI Recommendation")

    low_stock = df[df["Stock"] <= df["Reorder Level"]]

    if not low_stock.empty:
        item = low_stock.sort_values(by="Stock").iloc[0]

        st.warning(
            f"{item['Product']} needs restocking. "
            f"Current stock is {item['Stock']}, "
            f"reorder level is {item['Reorder Level']}."
        )
    else:
        st.success("Inventory level looks healthy.")

    st.divider()

    st.subheader("Recent Inventory Records")
    st.dataframe(df.head(10), use_container_width=True)

else:
    st.info("No inventory records found. Add products from the Inventory page first.")