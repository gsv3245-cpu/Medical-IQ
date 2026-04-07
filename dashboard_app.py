import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

st.set_page_config(page_title="Hospital Big Data Analytics",page_icon="🏥",layout="wide",initial_sidebar_state="expanded")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
html,body,[class*="css"]{font-family:'Inter',sans-serif;background:#0a0e1a;color:#e2e8f0;}
.main,.block-container{background:#0a0e1a;}
section[data-testid="stSidebar"]{background:#0d1225;border-right:1px solid #1e2d4a;}
.stTabs [data-baseweb="tab-list"]{background:#0d1225;border-radius:10px;padding:4px;gap:2px;}
.stTabs [data-baseweb="tab"]{background:transparent;color:#64748b;border-radius:8px;font-size:0.78rem;font-weight:500;padding:6px 14px;}
.stTabs [aria-selected="true"]{background:#1e3a5f !important;color:#60a5fa !important;}
.kpi-card{background:#0d1225;border:1px solid #1e2d4a;border-top:3px solid;border-radius:10px;padding:16px 18px;}
.kpi-label{font-size:0.65rem;color:#64748b;text-transform:uppercase;letter-spacing:0.1em;}
.kpi-value{font-size:1.7rem;font-weight:700;line-height:1.1;margin:4px 0 2px;}
.kpi-sub{font-size:0.68rem;color:#475569;}
.section-title{font-size:0.82rem;font-weight:600;color:#94a3b8;text-transform:uppercase;letter-spacing:0.08em;margin:22px 0 10px;padding-bottom:6px;border-bottom:1px solid #1e2d4a;}
.insight{background:#0d1225;border-left:3px solid #3b82f6;border-radius:0 8px 8px 0;padding:10px 14px;font-size:0.78rem;color:#94a3b8;line-height:1.6;margin:8px 0 16px;}
.insight b{color:#60a5fa;}
.banner{background:#0d1225;border:1px solid #1e3a5f;border-radius:14px;padding:24px 30px;margin-bottom:18px;}
.banner h1{font-size:1.8rem;font-weight:700;color:#e2e8f0;margin:0 0 4px;}
.banner p{font-size:0.8rem;color:#475569;margin:0 0 10px;}
.badge{display:inline-block;background:rgba(59,130,246,0.12);border:1px solid rgba(59,130,246,0.25);color:#60a5fa;font-size:0.65rem;padding:2px 10px;border-radius:20px;margin-right:6px;}
</style>""",unsafe_allow_html=True)

BG="#0a0e1a";BG2="#0d1225";GRID="#1e2d4a";TXT="#e2e8f0";TXT2="#94a3b8"
PAL=["#3b82f6","#06b6d4","#10b981","#f59e0b","#ef4444","#8b5cf6","#ec4899","#14b8a6","#f97316","#a3e635"]
OUTCOME_CLR={"Recovered":"#10b981","Discharged":"#3b82f6","Referred":"#f59e0b","Deceased":"#ef4444","Unknown":"#6b7280"}

def BL(title="",h=340):
    return dict(paper_bgcolor=BG2,plot_bgcolor=BG2,
        font=dict(family="Inter,sans-serif",color=TXT2,size=11),
        margin=dict(t=40 if title else 20,b=24,l=10,r=10),
        xaxis=dict(gridcolor=GRID,linecolor=GRID,zeroline=False,tickfont=dict(color=TXT2)),
        yaxis=dict(gridcolor=GRID,linecolor=GRID,zeroline=False,tickfont=dict(color=TXT2)),
        legend=dict(bgcolor="rgba(0,0,0,0)",font=dict(size=10,color=TXT2)),
        title=dict(text=title,font=dict(size=12,color=TXT),x=0.01),
        height=h,hoverlabel=dict(bgcolor=BG2,font_size=11))

@st.cache_data(show_spinner="Loading data...")
def load():
    df=pd.read_csv("/content/processed_hospital_data.csv")
    for c in ["treatment_cost","hospital_stay_days","age","satisfaction_score","risk_score","cost_per_day","year","month"]:
        if c in df.columns: df[c]=pd.to_numeric(df[c],errors="coerce")
    df.dropna(subset=["treatment_cost","age","hospital_stay_days"],inplace=True)
    # Use EXACT values from the CSV — no replacement needed
    age_order=["Child (<18)","Young (18\u201334)","Adult (35\u201349)","Middle-Aged (50\u201364)","Senior (65+)"]
    cost_order=["Low (<\u20b920K)","Medium (\u20b920K\u201375K)","High (\u20b975K\u20132L)","Very High (>\u20b92L)"]
    stay_order=["Short (1\u20133d)","Medium (4\u20137d)","Long (8\u201314d)","Extended (15d+)"]
    sea_order=["Winter","Summer","Monsoon","Post-Monsoon"]
    if "age_group"     in df.columns: df["age_group"]=pd.Categorical(df["age_group"],categories=age_order,ordered=True)
    if "cost_category" in df.columns: df["cost_category"]=pd.Categorical(df["cost_category"],categories=cost_order,ordered=True)
    if "stay_category" in df.columns: df["stay_category"]=pd.Categorical(df["stay_category"],categories=stay_order,ordered=True)
    if "season"        in df.columns: df["season"]=pd.Categorical(df["season"],categories=sea_order,ordered=True)
    return df

df=load()

with st.sidebar:
    st.markdown("### 🏥 Filters")
    st.markdown("---")
    sel_city =st.multiselect("City",      sorted(df["city"].unique()),      default=sorted(df["city"].unique()))
    sel_diag =st.multiselect("Diagnosis", sorted(df["diagnosis"].unique()), default=sorted(df["diagnosis"].unique()))
    sel_year =st.multiselect("Year",      sorted(df["year"].dropna().astype(int).unique()), default=sorted(df["year"].dropna().astype(int).unique()))
    sel_gen  =st.multiselect("Gender",    df["gender"].unique().tolist(),    default=df["gender"].unique().tolist())
    sel_ins  =st.multiselect("Insurance", df["insurance"].unique().tolist(), default=df["insurance"].unique().tolist())
    sel_ward =st.multiselect("Ward",      sorted(df["ward_type"].dropna().unique()), default=sorted(df["ward_type"].dropna().unique()))
    st.markdown("---")
    st.markdown(f"<div style='font-size:0.72rem;color:#475569;line-height:2;'>📊 Total <b style='color:#60a5fa'>{len(df):,}</b> rows<br>⚙️ Engine <b style='color:#60a5fa'>PySpark</b><br>📅 <b style='color:#60a5fa'>2019–2024</b></div>",unsafe_allow_html=True)

fdf=df[df["city"].isin(sel_city)&df["diagnosis"].isin(sel_diag)&df["year"].isin(sel_year)&df["gender"].isin(sel_gen)&df["insurance"].isin(sel_ins)&df["ward_type"].isin(sel_ward)].copy()
if len(fdf)==0: st.warning("No data matches filters."); st.stop()

st.markdown(f"<div class='banner'><h1>🏥 Hospital Big Data Analytics</h1><p>FA2 · BDCCT · Big Data Concepts & Use Cases · Healthcare Domain</p><span class='badge'>PySpark</span><span class='badge'>{len(fdf):,} records</span><span class='badge'>5Vs</span><span class='badge'>2019–2024</span><span class='badge'>10 Insights</span></div>",unsafe_allow_html=True)

readmit_pct=(fdf["readmitted"]=="Yes").mean()*100
mort_pct=(fdf["outcome"]=="Deceased").mean()*100
k=st.columns(6)
kpis=[("#3b82f6","Total Patients",f"{len(fdf):,}","filtered"),
      ("#06b6d4","Avg Cost",f"\u20b9{fdf['treatment_cost'].mean()/1000:.1f}K","per admission"),
      ("#10b981","Avg Stay",f"{fdf['hospital_stay_days'].mean():.1f}d","days"),
      ("#ef4444","Readmission",f"{readmit_pct:.1f}%","of patients"),
      ("#f59e0b","Mortality",f"{mort_pct:.1f}%","deceased"),
      ("#8b5cf6","Avg Risk",f"{fdf['risk_score'].mean():.2f}","scale 0-5")]
for col,(color,label,val,sub) in zip(k,kpis):
    col.markdown(f"<div class='kpi-card' style='border-top-color:{color}'><div class='kpi-label'>{label}</div><div class='kpi-value' style='color:{color}'>{val}</div><div class='kpi-sub'>{sub}</div></div>",unsafe_allow_html=True)
st.markdown("<br>",unsafe_allow_html=True)

t1,t2,t3,t4,t5,t6=st.tabs(["📊 Disease & Demographics","💰 Cost & Insurance","🏥 Operations","❤️ Outcomes & Risk","📅 Trends & Seasons","🔬 Data Explorer"])

# ── TAB 1 ──────────────────────────────────────────────────────────────────
with t1:
    st.markdown("<div class='section-title'>Disease Landscape</div>",unsafe_allow_html=True)
    c1,c2,c3=st.columns([1.2,1,0.9])
    with c1:
        d=fdf["diagnosis"].value_counts().reset_index();d.columns=["Diagnosis","Count"]
        fig=px.bar(d,x="Count",y="Diagnosis",orientation="h",color="Diagnosis",color_discrete_sequence=PAL,text="Count")
        fig.update_traces(texttemplate="%{text:,}",textposition="outside",marker_line_width=0)
        fig.update_layout(**BL("Patient Count by Diagnosis"),showlegend=False);st.plotly_chart(fig,use_container_width=True)
    with c2:
        ac=fdf.groupby("diagnosis")["treatment_cost"].mean().reset_index();ac.columns=["Diagnosis","Avg Cost"];ac=ac.sort_values("Avg Cost",ascending=False)
        fig=px.bar(ac,x="Diagnosis",y="Avg Cost",color="Avg Cost",color_continuous_scale=[[0,"#1e3a5f"],[0.5,"#3b82f6"],[1,"#ef4444"]],text=ac["Avg Cost"].apply(lambda x:f"\u20b9{x/1000:.0f}K"))
        fig.update_traces(textposition="outside",marker_line_width=0);fig.update_layout(**BL("Avg Cost by Diagnosis"),coloraxis_showscale=False);fig.update_xaxes(tickangle=30);st.plotly_chart(fig,use_container_width=True)
    with c3:
        g=fdf["gender"].value_counts().reset_index();g.columns=["Gender","Count"]
        fig=px.pie(g,values="Count",names="Gender",hole=0.55,color_discrete_sequence=["#3b82f6","#ec4899"])
        fig.update_traces(textfont_size=11,textfont_color=TXT);fig.update_layout(**BL("Gender Split"));st.plotly_chart(fig,use_container_width=True)
    cc=fdf[fdf.diagnosis=="Cancer"]["treatment_cost"].mean();fc=fdf[fdf.diagnosis=="Flu/Viral"]["treatment_cost"].mean()
    st.markdown(f"<div class='insight'>💡 <b>Cancer</b> costs \u20b9{cc/1000:.0f}K on avg — <b>{cc/fc:.1f}x</b> more than Flu/Viral. <b>Diabetes</b> is the most common diagnosis ({fdf[fdf.diagnosis=='Diabetes'].shape[0]:,} patients).</div>",unsafe_allow_html=True)

    st.markdown("<div class='section-title'>Age & Demographics</div>",unsafe_allow_html=True)
    c4,c5,c6=st.columns(3)
    with c4:
        fig=px.histogram(fdf,x="age",nbins=25,color_discrete_sequence=["#3b82f6"])
        fig.update_traces(marker_line_width=0);fig.update_layout(**BL("Age Distribution"));st.plotly_chart(fig,use_container_width=True)
    with c5:
        ag=fdf.groupby(["age_group","gender"])["risk_score"].mean().reset_index();ag=ag.sort_values("age_group")
        fig=px.bar(ag,x="age_group",y="risk_score",color="gender",barmode="group",color_discrete_map={"Male":"#3b82f6","Female":"#ec4899"})
        fig.update_traces(marker_line_width=0);fig.update_layout(**BL("Risk Score by Age Group"));fig.update_xaxes(tickangle=25);st.plotly_chart(fig,use_container_width=True)
    with c6:
        bp=fdf["blood_pressure"].value_counts().reset_index();bp.columns=["BP","Count"]
        fig=px.pie(bp,values="Count",names="BP",hole=0.45,color_discrete_sequence=["#10b981","#f59e0b","#ef4444","#8b5cf6"])
        fig.update_traces(textfont_size=11,textfont_color=TXT);fig.update_layout(**BL("Blood Pressure Distribution"));st.plotly_chart(fig,use_container_width=True)

    st.markdown("<div class='section-title'>Diagnosis × Admission Type Heatmap</div>",unsafe_allow_html=True)
    hp=fdf.groupby(["diagnosis","admission_type"]).size().reset_index(name="count").pivot(index="diagnosis",columns="admission_type",values="count").fillna(0)
    fig=px.imshow(hp,color_continuous_scale=[[0,BG2],[0.5,"#1e3a5f"],[1,"#3b82f6"]],aspect="auto",text_auto=True)
    fig.update_layout(**BL("Patient Count: Diagnosis x Admission Type",h=300));fig.update_coloraxes(showscale=False);st.plotly_chart(fig,use_container_width=True)

# ── TAB 2 ──────────────────────────────────────────────────────────────────
with t2:
    st.markdown("<div class='section-title'>Cost Distribution</div>",unsafe_allow_html=True)
    c1,c2=st.columns(2)
    with c1:
        cc=fdf["cost_category"].value_counts().reset_index();cc.columns=["Category","Count"];cc=cc.sort_values("Category")
        fig=px.pie(cc,values="Count",names="Category",hole=0.5,color_discrete_sequence=["#10b981","#3b82f6","#f59e0b","#ef4444"])
        fig.update_traces(textfont_size=11,textfont_color=TXT);fig.update_layout(**BL("Cost Category Distribution"));st.plotly_chart(fig,use_container_width=True)
    with c2:
        id2=fdf.groupby(["insurance","diagnosis"])["treatment_cost"].mean().reset_index()
        fig=px.bar(id2,x="diagnosis",y="treatment_cost",color="insurance",barmode="group",color_discrete_map={"Yes":"#10b981","No":"#ef4444"},text=id2["treatment_cost"].apply(lambda x:f"\u20b9{x/1000:.0f}K"))
        fig.update_traces(textposition="outside",marker_line_width=0);fig.update_layout(**BL("Avg Cost: Insured vs Uninsured"));fig.update_xaxes(tickangle=30);st.plotly_chart(fig,use_container_width=True)
    c3,c4=st.columns(2)
    with c3:
        if "stay_category" in fdf.columns:
            sc=fdf.groupby(["stay_category","diagnosis"])["treatment_cost"].mean().reset_index();sc=sc.sort_values("stay_category")
            fig=px.line(sc,x="stay_category",y="treatment_cost",color="diagnosis",markers=True,color_discrete_sequence=PAL)
            fig.update_layout(**BL("Cost vs Length of Stay"));st.plotly_chart(fig,use_container_width=True)
    with c4:
        prov=fdf[fdf["insurance"]=="Yes"]["insurance_provider"].dropna().value_counts().reset_index();prov.columns=["Provider","Count"];prov=prov.head(5)
        fig=px.bar(prov,x="Provider",y="Count",color="Count",color_continuous_scale=[[0,"#1e3a5f"],[1,"#06b6d4"]],text="Count")
        fig.update_traces(textposition="outside",marker_line_width=0);fig.update_layout(**BL("Top 5 Insurance Providers"),coloraxis_showscale=False);st.plotly_chart(fig,use_container_width=True)

    st.markdown("<div class='section-title'>Cost per Day: Ward x Diagnosis</div>",unsafe_allow_html=True)
    cpd=fdf.groupby(["ward_type","diagnosis"])["cost_per_day"].mean().reset_index()
    fig=px.bar(cpd,x="diagnosis",y="cost_per_day",color="ward_type",barmode="group",color_discrete_sequence=PAL)
    fig.update_traces(marker_line_width=0);fig.update_layout(**BL("Daily Cost by Ward x Diagnosis",h=320));fig.update_xaxes(tickangle=30);st.plotly_chart(fig,use_container_width=True)
    unins=( fdf["insurance"]=="No").mean()*100
    st.markdown(f"<div class='insight'>💡 <b>{unins:.1f}%</b> of patients are uninsured. ICU patients without insurance face the steepest financial burden. Longer stays consistently raise costs across all diagnoses.</div>",unsafe_allow_html=True)

# ── TAB 3 ──────────────────────────────────────────────────────────────────
with t3:
    st.markdown("<div class='section-title'>City-wise Healthcare Burden</div>",unsafe_allow_html=True)
    c1,c2=st.columns(2)
    with c1:
        cs=fdf.groupby("city").agg(patients=("patient_id","count"),avg_cost=("treatment_cost","mean")).reset_index().sort_values("patients",ascending=False)
        fig=make_subplots(specs=[[{"secondary_y":True}]])
        fig.add_trace(go.Bar(x=cs["city"],y=cs["patients"],name="Patients",marker_color="#3b82f6",opacity=0.8),secondary_y=False)
        fig.add_trace(go.Scatter(x=cs["city"],y=cs["avg_cost"],name="Avg Cost",mode="lines+markers",line=dict(color="#f59e0b",width=2.5),marker=dict(size=8,color="#f59e0b")),secondary_y=True)
        fig.update_layout(**BL("City Volume and Avg Cost"));fig.update_yaxes(gridcolor=GRID,tickfont=dict(color=TXT2),secondary_y=False);fig.update_yaxes(gridcolor=GRID,tickfont=dict(color=TXT2),secondary_y=True);st.plotly_chart(fig,use_container_width=True)
    with c2:
        wo=fdf.groupby(["ward_type","outcome"]).size().reset_index(name="count")
        fig=px.bar(wo,x="ward_type",y="count",color="outcome",barmode="stack",color_discrete_map=OUTCOME_CLR)
        fig.update_traces(marker_line_width=0);fig.update_layout(**BL("Ward Type vs Outcome"));st.plotly_chart(fig,use_container_width=True)
    c3,c4,c5=st.columns(3)
    with c3:
        adm=fdf["admission_type"].value_counts().reset_index();adm.columns=["Type","Count"]
        fig=px.pie(adm,values="Count",names="Type",hole=0.5,color_discrete_sequence=["#ef4444","#f59e0b","#10b981"])
        fig.update_traces(textfont_size=11,textfont_color=TXT);fig.update_layout(**BL("Admission Type Split"));st.plotly_chart(fig,use_container_width=True)
    with c4:
        if "stay_category" in fdf.columns:
            stc=fdf.groupby(["stay_category","diagnosis"]).size().reset_index(name="count");stc=stc.sort_values("stay_category")
            fig=px.bar(stc,x="stay_category",y="count",color="diagnosis",color_discrete_sequence=PAL)
            fig.update_traces(marker_line_width=0);fig.update_layout(**BL("Stay Duration by Diagnosis"));fig.update_xaxes(tickangle=20);st.plotly_chart(fig,use_container_width=True)
    with c5:
        spec=fdf["doctor_specialty"].value_counts().reset_index();spec.columns=["Specialty","Count"]
        fig=px.bar(spec,x="Count",y="Specialty",orientation="h",color="Count",color_continuous_scale=[[0,"#1e3a5f"],[1,"#8b5cf6"]],text="Count")
        fig.update_traces(textposition="outside",marker_line_width=0);fig.update_layout(**BL("Patients by Specialty"),coloraxis_showscale=False);st.plotly_chart(fig,use_container_width=True)
    st.markdown("<div class='section-title'>Avg Stay: City x Ward Heatmap</div>",unsafe_allow_html=True)
    cwp=fdf.groupby(["city","ward_type"])["hospital_stay_days"].mean().reset_index().pivot(index="city",columns="ward_type",values="hospital_stay_days").fillna(0)
    fig=px.imshow(cwp,color_continuous_scale=[[0,BG2],[0.5,"#1e3a5f"],[1,"#3b82f6"]],aspect="auto",text_auto=".1f")
    fig.update_layout(**BL("Avg Stay Days: City x Ward",h=300));st.plotly_chart(fig,use_container_width=True)
    top_city=cs.iloc[0]["city"];top_cnt=int(cs.iloc[0]["patients"])
    st.markdown(f"<div class='insight'>💡 <b>{top_city}</b> leads with {top_cnt:,} patients. Emergency admissions account for <b>{(fdf.admission_type=='Emergency').mean()*100:.1f}%</b> of all cases. ICU has longest avg stay and highest daily cost.</div>",unsafe_allow_html=True)

# ── TAB 4 ──────────────────────────────────────────────────────────────────
with t4:
    st.markdown("<div class='section-title'>Mortality Analysis</div>",unsafe_allow_html=True)
    c1,c2=st.columns(2)
    with c1:
        mort=fdf.groupby("diagnosis").apply(lambda x:(x["outcome"]=="Deceased").mean()*100).reset_index();mort.columns=["Diagnosis","Mortality %"];mort=mort.sort_values("Mortality %",ascending=False)
        fig=go.Figure(go.Funnel(y=mort["Diagnosis"],x=mort["Mortality %"],textinfo="value+percent initial",marker=dict(color=PAL[:len(mort)],line=dict(width=0)),textfont=dict(color=TXT,size=11)))
        layout=BL("Mortality Rate (%) by Diagnosis")
        layout["xaxis"]["visible"]=False   # fix: modify dict, not pass twice
        fig.update_layout(**layout);st.plotly_chart(fig,use_container_width=True)
    with c2:
        od=fdf.groupby(["diagnosis","outcome"]).size().reset_index(name="count")
        fig=px.bar(od,x="diagnosis",y="count",color="outcome",barmode="stack",color_discrete_map=OUTCOME_CLR)
        fig.update_traces(marker_line_width=0);fig.update_layout(**BL("Outcome Distribution by Diagnosis"));fig.update_xaxes(tickangle=30);st.plotly_chart(fig,use_container_width=True)
    st.markdown("<div class='section-title'>Readmission & Risk Scoring</div>",unsafe_allow_html=True)
    c3,c4,c5=st.columns(3)
    with c3:
        rr=fdf.groupby("diagnosis").apply(lambda x:(x["readmitted"]=="Yes").mean()*100).reset_index();rr.columns=["Diagnosis","Rate"];rr=rr.sort_values("Rate",ascending=True)
        fig=go.Figure(go.Bar(x=rr["Rate"],y=rr["Diagnosis"],orientation="h",marker=dict(color=rr["Rate"],colorscale=[[0,"#1e3a5f"],[0.5,"#f59e0b"],[1,"#ef4444"]],showscale=False,line_width=0),text=rr["Rate"].apply(lambda x:f"{x:.1f}%"),textposition="outside",textfont=dict(color=TXT2,size=10)))
        fig.update_layout(**BL("Readmission Rate by Diagnosis"));st.plotly_chart(fig,use_container_width=True)
    with c4:
        rs=fdf["risk_score"].value_counts().sort_index().reset_index();rs.columns=["Score","Count"];rs["Label"]=rs["Score"].apply(lambda x:f"Score {int(x)}")
        fig=px.pie(rs,values="Count",names="Label",hole=0.55,color_discrete_sequence=["#10b981","#3b82f6","#06b6d4","#f59e0b","#f97316","#ef4444"])
        fig.update_traces(textfont_size=10,textfont_color=TXT);fig.update_layout(**BL("Risk Score Distribution (0-5)"));st.plotly_chart(fig,use_container_width=True)
    with c5:
        smp=fdf.sample(min(3000,len(fdf)),random_state=42)
        fig=px.scatter(smp,x="age",y="treatment_cost",color="risk_score",color_continuous_scale=[[0,"#1e3a5f"],[0.5,"#f59e0b"],[1,"#ef4444"]],size="hospital_stay_days",opacity=0.55,hover_data=["diagnosis","city","outcome"],labels={"treatment_cost":"Cost","risk_score":"Risk"})
        fig.update_layout(**BL("Age vs Cost (colour=Risk, size=Stay)"));st.plotly_chart(fig,use_container_width=True)
    st.markdown("<div class='section-title'>Satisfaction: Insured vs Uninsured</div>",unsafe_allow_html=True)
    sat=fdf.groupby(["diagnosis","insurance"])["satisfaction_score"].mean().reset_index()
    fig=px.bar(sat,x="diagnosis",y="satisfaction_score",color="insurance",barmode="group",color_discrete_map={"Yes":"#10b981","No":"#ef4444"},text=sat["satisfaction_score"].apply(lambda x:f"{x:.1f}"))
    fig.update_traces(textposition="outside",marker_line_width=0);fig.update_layout(**BL("Avg Satisfaction Score by Diagnosis",h=300));fig.update_xaxes(tickangle=30);st.plotly_chart(fig,use_container_width=True)
    hr=fdf[fdf.risk_score>=4].shape[0]
    st.markdown(f"<div class='insight'>💡 <b>Cancer, Stroke, Kidney Disease</b> have the highest readmission rates. Overall: <b>{readmit_pct:.1f}%</b>. <b>{hr:,}</b> high-risk patients (score ≥4) need proactive intervention. Senior patients (65+) show highest avg risk scores.</div>",unsafe_allow_html=True)

# ── TAB 5 ──────────────────────────────────────────────────────────────────
with t5:
    st.markdown("<div class='section-title'>Year-wise Trends (2019-2024)</div>",unsafe_allow_html=True)
    c1,c2=st.columns(2)
    with c1:
        yr=fdf.groupby("year").agg(admissions=("patient_id","count"),avg_cost=("treatment_cost","mean")).reset_index()
        fig=make_subplots(specs=[[{"secondary_y":True}]])
        fig.add_trace(go.Bar(x=yr["year"],y=yr["admissions"],name="Admissions",marker_color="#3b82f6",opacity=0.75),secondary_y=False)
        fig.add_trace(go.Scatter(x=yr["year"],y=yr["avg_cost"],name="Avg Cost",mode="lines+markers",line=dict(color="#f59e0b",width=2.5),marker=dict(size=8,color="#f59e0b")),secondary_y=True)
        fig.update_layout(**BL("Year-wise Admissions and Avg Cost"));fig.update_yaxes(gridcolor=GRID,tickfont=dict(color=TXT2),secondary_y=False);fig.update_yaxes(gridcolor=GRID,tickfont=dict(color=TXT2),secondary_y=True);st.plotly_chart(fig,use_container_width=True)
    with c2:
        yd=fdf.groupby(["year","diagnosis"]).size().reset_index(name="count")
        fig=px.line(yd,x="year",y="count",color="diagnosis",markers=True,color_discrete_sequence=PAL)
        fig.update_layout(**BL("Diagnosis Trends by Year"));st.plotly_chart(fig,use_container_width=True)
    c3,c4=st.columns(2)
    with c3:
        sd=fdf.groupby(["season","diagnosis"]).size().reset_index(name="count");sd=sd.sort_values("season")
        fig=px.bar(sd,x="season",y="count",color="diagnosis",color_discrete_sequence=PAL)
        fig.update_traces(marker_line_width=0);fig.update_layout(**BL("Seasonal Disease Patterns"));st.plotly_chart(fig,use_container_width=True)
    with c4:
        sc=fdf.groupby("season")["treatment_cost"].mean().reset_index();sc=sc.sort_values("season")
        fig=px.bar(sc,x="season",y="treatment_cost",color="treatment_cost",color_continuous_scale=[[0,"#1e3a5f"],[1,"#3b82f6"]],text=sc["treatment_cost"].apply(lambda x:f"\u20b9{x/1000:.1f}K"))
        fig.update_traces(textposition="outside",marker_line_width=0);fig.update_layout(**BL("Avg Cost by Season"),coloraxis_showscale=False);st.plotly_chart(fig,use_container_width=True)
    if "month" in fdf.columns:
        st.markdown("<div class='section-title'>Monthly Admissions Heatmap</div>",unsafe_allow_html=True)
        mp=fdf.groupby(["year","month"]).size().reset_index(name="count").pivot(index="year",columns="month",values="count").fillna(0)
        mnames={1:"Jan",2:"Feb",3:"Mar",4:"Apr",5:"May",6:"Jun",7:"Jul",8:"Aug",9:"Sep",10:"Oct",11:"Nov",12:"Dec"}
        mp.columns=[mnames.get(c,c) for c in mp.columns]
        fig=px.imshow(mp,color_continuous_scale=[[0,BG2],[0.5,"#1e3a5f"],[1,"#3b82f6"]],aspect="auto",text_auto=",")
        fig.update_layout(**BL("Monthly Admissions (Year x Month)",h=280));st.plotly_chart(fig,use_container_width=True)
    st.markdown("<div class='section-title'>Big Data 5Vs — Applied in This Project</div>",unsafe_allow_html=True)
    v_cols=st.columns(5)
    vs=[("#3b82f6","VOLUME",f"{len(df):,} records. PySpark scales to crore-level on Hadoop without code changes."),
        ("#06b6d4","VELOCITY","Architected for Kafka streaming. PySpark can ingest live OPD/IPD feeds in real time."),
        ("#10b981","VARIETY",f"{len(df.columns)} features — clinical, financial, demographic, temporal, geographic."),
        ("#ef4444","VERACITY","Full PySpark pipeline: null imputation, dedup, outlier removal, type casting."),
        ("#8b5cf6","VALUE","10 insights: readmission, mortality, seasonal spikes, city burden, insurance gaps.")]
    for col,(color,title,desc) in zip(v_cols,vs):
        col.markdown(f"<div style='background:#0d1225;border-left:3px solid {color};border-radius:0 8px 8px 0;padding:12px 14px;'><div style='font-size:0.78rem;font-weight:600;color:{color};margin-bottom:5px;'>{title}</div><div style='font-size:0.71rem;color:#475569;line-height:1.6;'>{desc}</div></div>",unsafe_allow_html=True)

# ── TAB 6 ──────────────────────────────────────────────────────────────────
with t6:
    st.markdown("<div class='section-title'>Patient Data Explorer</div>",unsafe_allow_html=True)
    sc1,sc2,sc3=st.columns([2,2,1])
    with sc1: q=st.text_input("Search diagnosis or city","")
    with sc2: sort_c=st.selectbox("Sort by",["treatment_cost","age","hospital_stay_days","risk_score","satisfaction_score"])
    with sc3: nn=st.number_input("Rows",10,500,100,10)
    cols=["patient_id","age","age_group","gender","city","diagnosis","admission_type","ward_type","hospital_stay_days","stay_category","treatment_cost","cost_category","cost_per_day","insurance","insurance_provider","readmitted","risk_score","satisfaction_score","outcome","year","season","doctor_specialty","blood_pressure"]
    disp=fdf[[c for c in cols if c in fdf.columns]].copy()
    if q: disp=disp[disp["diagnosis"].str.contains(q,case=False,na=False)|disp["city"].str.contains(q,case=False,na=False)]
    disp=disp.sort_values(sort_c,ascending=False).head(nn)
    st.dataframe(disp,use_container_width=True,height=400)
    st.markdown(f"<div class='insight'>Showing <b>{len(disp):,}</b> records. Use sidebar filters + search to drill down.</div>",unsafe_allow_html=True)
    s1,s2,s3,s4=st.columns(4)
    s1.metric("Median Cost",f"\u20b9{fdf['treatment_cost'].median()/1000:.1f}K")
    s2.metric("Max Cost",   f"\u20b9{fdf['treatment_cost'].max()/1000:.0f}K")
    s3.metric("Median Stay",f"{fdf['hospital_stay_days'].median():.0f}d")
    s4.metric("Avg Satisfaction",f"{fdf['satisfaction_score'].mean():.2f}/5")

st.markdown("<div style='text-align:center;font-size:0.68rem;color:#334155;padding:12px 0;'>FA2 · BDCCT · Big Data Concepts & Use Cases · PySpark + Streamlit · 1,09,949 Records · 2019-2024</div>",unsafe_allow_html=True)
