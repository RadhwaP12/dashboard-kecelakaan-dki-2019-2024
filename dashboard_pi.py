import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# =========================
# LOAD DATA
# =========================

df_merge = pd.read_excel("data_bersih.xlsx")

# =========================
# KONFIGURASI HALAMAN
# =========================

st.set_page_config(
    page_title="Dashboard Kecelakaan DKI",
    page_icon="🚘",
    layout="wide"
)

# =========================
# JUDUL
# =========================

st.title("🚘 Dashboard Analisis Kecelakaan DKI Jakarta 2019–2024")

st.markdown("---")

# =========================
# FILTER TAHUN
# =========================

daftar_tahun = sorted(df_merge["Tahun"].unique())

opsi_tahun = ["Semua Tahun"] + daftar_tahun

tahun_dipilih = st.sidebar.multiselect(
    "📅 Pilih Tahun",
    options=opsi_tahun,
    default=["Semua Tahun"]
)

# Jika memilih "Semua Tahun", tampilkan seluruh data
if "Semua Tahun" in tahun_dipilih or len(tahun_dipilih) == 0:
    df = df_merge.copy()
    tahun_dipilih = daftar_tahun
else:
    df = df_merge[df_merge["Tahun"].isin(tahun_dipilih)]

# =========================
# SIDEBAR
# =========================

st.sidebar.markdown("---")

st.sidebar.info(
    """
Dashboard ini menampilkan analisis
kecelakaan lalu lintas DKI Jakarta
periode 2019–2024.
"""
)

# =========================
# KPI
# =========================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "🚗 Jumlah Kejadian",
        f"{int(df['Jumlah Kejadian'].sum()):,}"
    )

with col2:
    st.metric(
        "👥 Total Korban",
        f"{int(df['Jumlah Korban'].sum()):,}"
    )

with col3:
    st.metric(
        "☠ Korban Meninggal",
        f"{int(df['Korban Mati'].sum()):,}"
    )

with col4:
    st.metric(
        "🚘 Total Kendaraan",
        f"{int(df['Total Kendaraan'].sum()):,}"
    )

# =========================
# ADAPTIVE DASHBOARD
# =========================

if len(df) == 1:

    st.subheader(f"📅 Analisis Tahun {df['Tahun'].iloc[0]}")

    st.success(
    "Dashboard otomatis berubah ke mode Single Year."
    )

    st.markdown("---")

    col1, col2 = st.columns(2)
    col3, col4 = st.columns(2)


    with col1:

        fig1 = px.bar(
            df,
            x=df["Tahun"].astype(str),
            y="Jumlah Kejadian",
            text="Jumlah Kejadian",
            title="Jumlah Kejadian"
        )

        fig1.update_xaxes(type="category")

        fig1.update_traces(
            textposition="outside"
        )

        st.plotly_chart(
            fig1,
            use_container_width=True
        )

    with col2:

        korban = {
            "Kategori":[
                "Korban Mati",
                "Luka Berat",
                "Luka Ringan"
            ],

            "Jumlah":[
                df["Korban Mati"].iloc[0],
                df["Korban Luka Berat"].iloc[0],
                df["Korban Luka Ringan"].iloc[0]
            ]
        }

        fig2 = px.pie(
            korban,
            names="Kategori",
            values="Jumlah",
            hole=0.6,
            title="🍩 Jenis Korban"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

        
    with col3:

        fig3 = px.bar(
            korban,
            x="Jumlah",
            y="Kategori",
            orientation="h",
            text="Jumlah",
            title="📊 Perbandingan Jenis Korban"
        )

        fig3.update_layout(
             height=450,
             margin=dict(
                l=80,
                r=40
        )
            )

        st.plotly_chart(
            fig3,
            use_container_width=True
        )

    with col4:

        fatalitas = (
            df["Korban Mati"].iloc[0]
            /
            df["Jumlah Kejadian"].iloc[0]
        )*100

        fig4 = go.Figure()

        fig4.add_trace(
            go.Indicator(
                mode="gauge+number",

                value=fatalitas,

                title={
                    "text":"☠ Tingkat Fatalitas (%)"
                },

                gauge={
                    "axis":{
                        "range":[0,10]
                    }
                }
            )
        )

        fig4.update_layout(
            height=400
        )   

        st.plotly_chart(
            fig4,
            use_container_width=True
        )

else:
    col_chart3, col_chart4 = st.columns(2)

if len(df) == 1:

    # ======================
    # SINGLE YEAR
    # ======================

    pass
    # Bar
    # Pie
    # Horizontal Bar
    # Gauge

else:

    # ======================
    # MULTI YEAR
    # ======================

    st.subheader("📈 Analisis Multi Tahun")

    st.markdown("---")

    col_chart1, col_chart2 = st.columns(2)

    # Chart 1
    with col_chart1:

        fig1 = px.line(
            df,
            x="Tahun",
            y="Jumlah Kejadian",
            markers=True,
            title="📈 Tren Jumlah Kejadian Kecelakaan"
        )

        st.plotly_chart(fig1, use_container_width=True)

    # Chart 2
    with col_chart2:

        fig2 = px.bar(
            df,
            x="Tahun",
            y="Korban Mati",
            title="📊 Korban Meninggal"
        )

        st.plotly_chart(fig2, use_container_width=True)

    col_chart3, col_chart4 = st.columns(2)

    # Chart 3
    with col_chart3:

        df_korban = df.melt(
            id_vars="Tahun",
            value_vars=[
                "Korban Mati",
                "Korban Luka Berat",
                "Korban Luka Ringan"
            ],
            var_name="Kategori",
            value_name="Jumlah"
        )

        fig3 = px.bar(
            df_korban,
            x="Tahun",
            y="Jumlah",
            color="Kategori",
            barmode="stack",
            title="📊 Perbandingan Jenis Korban"
        )

        st.plotly_chart(fig3, use_container_width=True)

    # Chart 4
    with col_chart4:

        fig4 = px.area(
            df,
            x="Tahun",
            y="Total Kendaraan",
            title="📉 Perkembangan Jumlah Kendaraan"
        )

        st.plotly_chart(fig4, use_container_width=True)

    # ======================
    # CHART 5
    # ======================

    st.markdown("---")

    df_fatalitas = df.copy()

    df_fatalitas["Tingkat Fatalitas"] = (
        df_fatalitas["Korban Mati"]
        /
        df_fatalitas["Jumlah Kejadian"]
    ) * 100

    fig5 = px.line(
        df_fatalitas,
        x="Tahun",
        y="Tingkat Fatalitas",
        markers=True,
        title="📈 Tingkat Fatalitas Kecelakaan (%)"
    )

    st.plotly_chart(
        fig5,
        use_container_width=True
    )

# =========================
# INSIGHT DASHBOARD
# =========================

st.markdown("---")

st.subheader("📝 Kesimpulan")

if len(df) == 1:

    tahun = int(df["Tahun"].iloc[0])

    st.success(f"""
Pada tahun **{tahun}** tercatat sebanyak **{int(df['Jumlah Kejadian'].iloc[0]):,} kejadian kecelakaan**
dengan **{int(df['Jumlah Korban'].iloc[0]):,} korban**.

Korban meninggal mencapai **{int(df['Korban Mati'].iloc[0]):,} orang**
atau sekitar **{fatalitas:.2f}%** dari seluruh kejadian kecelakaan.

Dashboard pada mode ini berfokus untuk memberikan gambaran kondisi kecelakaan
pada satu tahun sehingga memudahkan analisis secara lebih detail.
""")

else:

    total_kecelakaan = int(df["Jumlah Kejadian"].sum())
    total_korban = int(df["Jumlah Korban"].sum())

    tahun_tertinggi = df.loc[
        df["Jumlah Kejadian"].idxmax(),
        "Tahun"
    ]

    tahun_terendah = df.loc[
        df["Jumlah Kejadian"].idxmin(),
        "Tahun"
    ]

    if df["Jumlah Kejadian"].iloc[-1] > df["Jumlah Kejadian"].iloc[0]:
        tren = "meningkat"

    elif df["Jumlah Kejadian"].iloc[-1] < df["Jumlah Kejadian"].iloc[0]:
        tren = "menurun"

    else:
        tren = "relatif stabil"

    st.success(f"""
Pada rentang tahun **{min(tahun_dipilih)}–{max(tahun_dipilih)}**, jumlah kecelakaan menunjukkan tren **{tren}**.

Selama periode tersebut tercatat **{total_kecelakaan:,} kejadian**
dengan **{total_korban:,} korban**.

Jumlah kecelakaan tertinggi terjadi pada tahun **{tahun_tertinggi}**,
sedangkan jumlah terendah terjadi pada tahun **{tahun_terendah}**.
""")