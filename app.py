import streamlit as st
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="GISPrime Income Potential Calculator", page_icon="📈", layout="wide")

st.markdown('''
<style>
.stApp{background:#f7f9fb}.block-container{max-width:1100px;padding-top:2rem}
.hero{background:linear-gradient(135deg,#17365D,#1F8A8A);color:white;padding:34px 28px;border-radius:18px;text-align:center}
.hero h1{margin:0;font-size:38px}.hero p{font-size:17px}
.card{background:white;border:1px solid #e1e5e9;border-radius:14px;padding:18px;text-align:center}
.label{color:#666;font-size:13px;font-weight:700}.value{color:#17365D;font-size:28px;font-weight:800}
.section{color:#17365D;font-size:24px;font-weight:800;margin:30px 0 12px}
.cta{background:#17365D;color:white;padding:24px;border-radius:14px;text-align:center;margin-top:28px}
.disclaimer{color:#666;font-size:12px;background:#eef1f4;padding:16px;border-radius:10px;margin-top:24px}
</style>''', unsafe_allow_html=True)

st.markdown('''<div class="hero"><h1>GISPrime Income Potential Calculator</h1>
<p>Build your scenario. Explore referral growth. See the illustration.</p></div>''', unsafe_allow_html=True)

st.markdown('<div class="section">Build Your Scenario</div>', unsafe_allow_html=True)
a,b,c=st.columns(3)
with a: direct=st.slider("Direct Referrals",1,10,2)
with b: layers=st.slider("Number of Layers",1,10,10)
with c: income=st.number_input("Income Per Referral ($)",0.0,100000.0,40.0,1.0)

rows=[]; cumulative=0
for layer in range(1,layers+1):
    new=direct*(2**(layer-1)); cumulative+=new
    rows.append([layer,new,cumulative,new*income])
df=pd.DataFrame(rows,columns=["Layer","New Referrals","Cumulative Referrals","Illustrated Income"])

total=int(df["Cumulative Referrals"].iloc[-1]); potential=float(df["Illustrated Income"].sum()); final=int(df["New Referrals"].iloc[-1])

for col,label,value in zip(st.columns(4),
    ["Direct Referrals","Total Referrals","Illustrated Income Potential","Final Layer"],
    [f"{direct:,}",f"{total:,}",f"${potential:,.0f}",f"{final:,}"]):
    with col: st.markdown(f'<div class="card"><div class="label">{label}</div><div class="value">{value}</div></div>',unsafe_allow_html=True)

st.markdown('<div class="section">Referral Growth</div>',unsafe_allow_html=True)
fig=go.Figure(go.Scatter(x=df.Layer,y=df["New Referrals"],mode="lines+markers"))
fig.update_layout(template="plotly_white",height=420,xaxis_title="Layer",yaxis_title="New Referrals")
st.plotly_chart(fig,use_container_width=True)

st.markdown('<div class="section">Layer-by-Layer Breakdown</div>',unsafe_allow_html=True)
show=df.copy()
show["New Referrals"]=show["New Referrals"].map(lambda x:f"{x:,}")
show["Cumulative Referrals"]=show["Cumulative Referrals"].map(lambda x:f"{x:,}")
show["Illustrated Income"]=show["Illustrated Income"].map(lambda x:f"${x:,.0f}")
st.dataframe(show,use_container_width=True,hide_index=True)

st.markdown('<div class="section">What If You Started With More Direct Referrals?</div>',unsafe_allow_html=True)
what=[]
for n in range(1,5):
    t=n*((2**layers)-1)
    what.append([n,t,t*income])
w=pd.DataFrame(what,columns=["Direct Referrals","Total Referrals","Illustrated Income Potential"])
wd=w.copy()
wd["Total Referrals"]=wd["Total Referrals"].map(lambda x:f"{x:,}")
wd["Illustrated Income Potential"]=wd["Illustrated Income Potential"].map(lambda x:f"${x:,.0f}")
st.dataframe(wd,use_container_width=True,hide_index=True)

st.markdown('''<div class="cta"><h2>Put Yourself in the Driver's Seat</h2>
<p>Explore the opportunity and start building something of your own.</p></div>''',unsafe_allow_html=True)
st.markdown('''<div class="disclaimer"><b>Important:</b> This calculator is an illustration based on the assumptions entered.
It is not a guarantee of income. Actual results may vary based on referrals, participation, retention,
qualification requirements, and the applicable GISPrime compensation plan.</div>''',unsafe_allow_html=True)
