import pandas as pd
import plotly.express as px
import streamlit as st
from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "changagoidem"

st.set_page_config(page_title="Thống kê bán hàng - changagoidem", layout="wide")


@st.cache_resource
def get_db():
    client = MongoClient(MONGO_URI)
    return client[DB_NAME]


def load_df(collection_name, sort_field=None):
    db = get_db()
    cursor = db[collection_name].find({}, {"_id": 0})
    if sort_field:
        cursor = cursor.sort(sort_field, -1)
    return pd.DataFrame(list(cursor))


st.title("📊 Thống kê bán hàng - changagoidem")

page = st.sidebar.radio(
    "Chọn thống kê (Job)",
    [
        "Job1 - Theo SKU",
        "Job2 - Theo thuộc tính",
        "Job3 - Theo thời gian",
        "Job4 - Mua kèm",
        "Job5 - Theo khách hàng",
    ],
)

if page == "Job1 - Theo SKU":
    st.header("Sản lượng & doanh thu theo SKU")
    df = load_df("analytics_sku", sort_field="Tổng_doanh_thu")
    if df.empty:
        st.warning("Chưa có dữ liệu. Hãy chạy run_job1.ps1 và load_job1_result.py trước.")
    else:
        st.metric("Tổng số SKU", len(df))
        top_n = st.slider("Số SKU hiển thị trên biểu đồ", 5, 50, 20)
        df_top = df.head(top_n)
        fig = px.bar(
            df_top, x="Mã_SKU", y="Tổng_doanh_thu", title=f"Top {top_n} SKU theo doanh thu"
        )
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(df, use_container_width=True)

elif page == "Job2 - Theo thuộc tính":
    st.header("Doanh thu theo Chất liệu x Phân loại")
    df = load_df("analytics_attribute", sort_field="Tổng_doanh_thu")
    if df.empty:
        st.warning("Chưa có dữ liệu. Hãy chạy run_job2.ps1 và load_job2_result.py trước.")
    else:
        df["Nhóm"] = df["Chất_liệu"] + " | " + df["Phân_loại"]
        fig = px.bar(
            df,
            x="Nhóm",
            y="Tổng_doanh_thu",
            color="Chất_liệu",
            title="Doanh thu theo Chất liệu x Phân loại",
        )
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(df, use_container_width=True)

elif page == "Job3 - Theo thời gian":
    st.header("Xu hướng doanh thu theo tháng")
    df = load_df("analytics_thoi_gian")
    if df.empty:
        st.warning("Chưa có dữ liệu. Hãy chạy run_job3.ps1 và load_job3_result.py trước.")
    else:
        df = df.sort_values("Năm_Tháng")
        fig = px.line(
            df, x="Năm_Tháng", y="Tổng_doanh_thu", markers=True, title="Doanh thu theo tháng"
        )
        st.plotly_chart(fig, use_container_width=True)
        fig2 = px.bar(df, x="Năm_Tháng", y="Tổng_số_lượng", title="Số lượng bán theo tháng")
        st.plotly_chart(fig2, use_container_width=True)
        st.dataframe(df, use_container_width=True)

elif page == "Job4 - Mua kèm":
    st.header("Cặp sản phẩm hay được mua kèm nhau")
    df = load_df("analytics_mua_kem", sort_field="Số_lần_mua_chung")
    if df.empty:
        st.warning("Chưa có dữ liệu. Hãy chạy run_job4.ps1 và load_job4_result.py trước.")
    else:
        max_count = int(df["Số_lần_mua_chung"].max())
        min_count = st.slider("Số lần mua chung tối thiểu", 1, max_count, 1)
        df_filtered = df[df["Số_lần_mua_chung"] >= min_count]
        st.metric("Số cặp SKU thỏa điều kiện", len(df_filtered))
        st.dataframe(df_filtered, use_container_width=True)

elif page == "Job5 - Theo khách hàng":
    st.header("Số đơn & doanh thu theo khách hàng")
    df = load_df("analytics_khach_hang", sort_field="Tổng_doanh_thu")
    if df.empty:
        st.warning("Chưa có dữ liệu. Hãy chạy run_job5.ps1 và load_job5_result.py trước.")
    else:
        top_n = st.slider("Số khách hàng hiển thị trên biểu đồ", 5, 50, 20)
        df_top = df.head(top_n)
        fig = px.bar(
            df_top, x="Mã_KH", y="Tổng_doanh_thu", title=f"Top {top_n} khách hàng theo doanh thu"
        )
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(df, use_container_width=True)
