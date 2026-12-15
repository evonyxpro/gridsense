import streamlit as st
from experiment import profile,dispatch
st.title("GridSense | Solar dispatch laboratory")
capacity=st.slider("Battery capacity (kWh)",1.0,15.0,5.0)
days=st.slider("Simulation days",1,30,14)
rows=profile(days=days)
st.line_chart({"Solar":[s for s,l in rows],"Demand":[l for s,l in rows]})
a=dispatch(rows,False,capacity); b=dispatch(rows,True,capacity)
st.bar_chart({"Greedy":a["unmet_kwh"],"Reserve aware":b["unmet_kwh"]})
st.json({"Greedy":a,"Reserve aware":b})
st.caption("Hourly synthetic energy data; no field validation.")
