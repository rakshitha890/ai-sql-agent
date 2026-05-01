import streamlit as st
import pandas as pd
from database import create_database
from agent import create_agent
import plotly.express as px

st.title("📊 AI SQL Data Analyst Agent")

# Upload CSV
uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file:
    engine, df = create_database(uploaded_file)

    st.subheader("📄 Data Preview")
    st.dataframe(df)

    agent = create_agent(engine)

    query = st.text_input("💬 Ask a question about your data")

    if query:
        with st.spinner("Thinking..."):
            response = agent.invoke(query)
        st.subheader("✅ Answer")
        st.write(response)

        # Visualization
        if len(df.columns) >= 3:
            fig = px.bar(df, x=df.columns[0], y=df.columns[2])
            st.plotly_chart(fig)