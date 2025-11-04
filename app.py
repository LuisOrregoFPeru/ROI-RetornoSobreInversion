import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="ROI • Retorno sobre la Inversión", layout="wide")
st.title("3️⃣ ROI • Retorno sobre la Inversión")

st.header("3️⃣ Retorno sobre la Inversión (ROI)")
inv=st.number_input("Costo de inversión (US$)",50000.0)
ben=st.number_input("Beneficio monetario (US$)",70000.0)
roi = ((ben-inv)/inv*100) if inv else np.nan
st.success(f"ROI: {roi:,.2f}%")
fig,ax=plt.subplots(); ax.bar(['Inversión','Beneficio'],[inv,ben]); st.pyplot(fig)
