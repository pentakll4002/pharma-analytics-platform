import os
import glob
import pandas as pd
import plotly.express as px
import streamlit as st
from dotenv import load_dotenv

st.set_page_config(page_title="Pharma Sales Analytics", layout="wide")
load_dotenv()


@st.cache_data(ttl=600)
def load_data():
    """Load sales data from Snowflake MARTS.FCT_SALES or fallback to local CSVs."""
    sf_account = os.getenv("SNOWFLAKE_ACCOUNT")
    sf_user = os.getenv("SNOWFLAKE_USER")
    sf_password = os.getenv("SNOWFLAKE_PASSWORD")

    if sf_account and sf_user and sf_password:
        try:
            import snowflake.connector

            conn = snowflake.connector.connect(
                account=sf_account,
                user=sf_user,
                password=sf_password,
                role=os.getenv("SNOWFLAKE_ROLE", "ACCOUNTADMIN"),
                warehouse=os.getenv("SNOWFLAKE_WAREHOUSE", "COMPUTE_WH"),
                database=os.getenv("SNOWFLAKE_DATABASE", "DBT_DB"),
                schema="MARTS",
            )
            query = """
                SELECT
                    transaction_id,
                    transaction_at,
                    branch_name,
                    category_path,
                    product_name,
                    quantity,
                    item_revenue,
                    gross_profit
                FROM FCT_SALES
                LIMIT 50000
            """
            df = pd.read_sql(query, conn)
            conn.close()
            df.columns = [c.lower() for c in df.columns]
            return df, "Snowflake (MARTS.FCT_SALES)"
        except Exception as exc:
            st.warning(f"Snowflake connection failed ({exc}). Falling back to local CSV.")

    csv_files = sorted(glob.glob(os.path.join("data", "*.csv")))
    if not csv_files:
        return pd.DataFrame(), "No data available"

    df = pd.read_csv(csv_files[0], nrows=10000)
    return df, f"Local CSV ({os.path.basename(csv_files[0])})"


def main():
    st.title("Pharma Retail Sales Analytics")
    df, source = load_data()
    st.caption(f"Data source: **{source}**")

    if df.empty:
        st.error("No data found to display.")
        return

    # Normalize column names if loaded from raw CSV
    if "item_revenue" in df.columns and "gross_profit" in df.columns:
        total_rev = df["item_revenue"].sum()
        total_profit = df["gross_profit"].sum()
        margin = (total_profit / total_rev * 100) if total_rev else 0
        total_tx = df["transaction_id"].nunique() if "transaction_id" in df.columns else len(df)

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Total Revenue", f"{total_rev:,.0f}")
        c2.metric("Gross Profit", f"{total_profit:,.0f}")
        c3.metric("Gross Margin", f"{margin:.1f}%")
        c4.metric("Transactions", f"{total_tx:,}")

        col_left, col_right = st.columns(2)
        if "branch_name" in df.columns:
            branch_df = df.groupby("branch_name", as_index=False)["item_revenue"].sum().sort_values("item_revenue", ascending=False)
            col_left.plotly_chart(px.bar(branch_df, x="branch_name", y="item_revenue", title="Revenue by Branch"), use_container_width=True)

        if "product_name" in df.columns:
            prod_df = df.groupby("product_name", as_index=False)["item_revenue"].sum().nlargest(10, "item_revenue")
            col_right.plotly_chart(px.bar(prod_df, x="item_revenue", y="product_name", orientation="h", title="Top 10 Products by Revenue"), use_container_width=True)
    else:
        st.dataframe(df.head(100), use_container_width=True)


if __name__ == "__main__":
    main()
