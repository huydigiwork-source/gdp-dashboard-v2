import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="USA GDP Dashboard", layout="wide")

st.title("🇺🇸 USA GDP Dashboard (1980-2029)")
st.markdown("**Nguồn**: [Wikipedia](https://en.wikipedia.org/wiki/Economy_of_the_United_States)")

# Tạo dữ liệu
data = {
    'Year': list(range(1980, 2030)),
    'GDP_Nominal': [2.857, 3.207, 3.344, 3.634, 4.038, 4.339, 4.580, 4.855, 5.236, 5.642,
                    5.963, 6.158, 6.520, 6.859, 7.287, 7.640, 8.073, 8.578, 9.063, 9.631,
                    10.251, 10.582, 10.929, 11.457, 12.217, 13.039, 13.816, 14.474, 14.770, 14.478,
                    15.049, 15.600, 16.254, 16.881, 17.608, 18.295, 18.805, 19.612, 20.657, 21.540,
                    21.375, 23.726, 26.055, 27.812, 29.298, 30.616, 31.821, 33.020, 34.258, 35.514],
    'GDP_Growth': [-0.3, 2.5, -1.8, 4.6, 7.2, 4.2, 3.5, 3.5, 4.2, 3.7,
                   1.9, -0.1, 3.5, 2.8, 4.0, 2.7, 3.8, 4.4, 4.5, 4.8,
                   4.1, 1.0, 1.7, 2.8, 3.9, 3.5, 2.8, 2.0, 0.1, -2.6,
                   2.7, 1.6, 2.3, 2.1, 2.5, 2.9, 1.8, 2.5, 3.0, 2.6,
                   -2.1, 6.2, 2.5, 2.9, 2.8, 2.0, 2.1, 2.1, 2.1, 1.9],
    'Unemployment': [7.2, 7.6, 9.7, 9.6, 7.5, 7.2, 7.0, 6.2, 5.5, 5.3,
                     5.6, 6.9, 7.5, 6.9, 6.1, 5.6, 5.4, 4.9, 4.5, 4.2,
                     4.0, 4.7, 5.8, 6.0, 5.5, 5.1, 4.6, 4.6, 5.8, 9.3,
                     9.6, 8.9, 8.1, 7.4, 6.1, 5.2, 4.9, 4.4, 3.9, 3.7,
                     8.1, 5.3, 3.6, 3.6, 4.0, 4.2, 4.1, 4.0, 3.9, 3.8],
    'Inflation': [13.5, 10.4, 6.2, 3.2, 4.4, 3.5, 1.9, 3.6, 4.1, 4.8,
                  5.4, 4.2, 3.0, 3.0, 2.6, 2.8, 2.9, 2.3, 1.5, 2.2,
                  3.4, 2.8, 1.6, 2.3, 2.7, 3.4, 3.2, 2.9, 3.8, -0.3,
                  1.6, 3.1, 2.1, 1.5, 1.6, 0.1, 1.3, 2.1, 2.4, 1.8,
                  1.2, 4.6, 7.9, 4.1, 2.9, 2.7, 2.4, 2.2, 2.2, 2.2]
}

df = pd.DataFrame(data)

# KPIs
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("🇺🇸 GDP 2024", f"${df[df['Year']==2024]['GDP_Nominal'].values[0]}T")
with col2:
    st.metric("📈 Growth 2024", f"{df[df['Year']==2024]['GDP_Growth'].values[0]}%")
with col3:
    st.metric("😟 Unemployment 2024", f"{df[df['Year']==2024]['Unemployment'].values[0]}%")

# Charts
st.header("📈 GDP Nominal")
fig1 = px.line(df, x='Year', y='GDP_Nominal', markers=True)
st.plotly_chart(fig1, use_container_width=True)

st.header("📊 GDP Growth")
fig2 = px.bar(df[df['Year']<=2024], x='Year', y='GDP_Growth', color='GDP_Growth', color_continuous_scale='RdYlGn')
st.plotly_chart(fig2, use_container_width=True)

st.header("😟 Unemployment Rate")
fig3 = px.line(df, x='Year', y='Unemployment', markers=True)
st.plotly_chart(fig3, use_container_width=True)

st.header("🔥 Inflation Rate")
fig4 = px.line(df, x='Year', y='Inflation', markers=True)
st.plotly_chart(fig4, use_container_width=True)