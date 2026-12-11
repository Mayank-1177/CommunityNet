import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import pydeck as pdk
from geopy.geocoders import Nominatim
from geopy.distance import geodesic
import io
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

st.set_page_config(page_title="CommunityNet | Broadband Sharing Planner", page_icon="🌐", layout="wide")

# ---------------- THEME ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] {font-family:'DM Sans',sans-serif;}
.stApp {background:#0b0712; color:#eee7ff;}
.block-container {padding-top:1.6rem; padding-bottom:2.5rem; max-width:1450px;}
[data-testid="stSidebar"] {background:#10091b; border-right:1px solid #39204f;}
[data-testid="stSidebar"] * {color:#eee7ff !important;}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {color:#aab9d2 !important;}
[data-testid="stMetric"] {background:#170f24; border:1px solid #48265f; padding:18px 20px; border-radius:16px; box-shadow:0 4px 18px rgba(24,49,83,.04);}
[data-testid="stMetricLabel"] {color:#c1a9d8;}
[data-testid="stMetricValue"] {color:#f5eaff; font-weight:800;}
div.stButton > button {border-radius:10px; font-weight:700; min-height:2.7rem;}
div.stButton > button[kind="primary"] {background:#8b35d1; border:1px solid #c45cff;}
div.stButton > button[kind="primary"]:hover {background:#a947f0;}
.hero {background:linear-gradient(115deg,#10091b 0%,#32104b 58%,#7b1e78 100%); padding:30px 34px; border-radius:22px; color:white; margin-bottom:22px; box-shadow:0 12px 34px rgba(190,45,220,.18); border:1px solid #7b35a0;}
.hero h1 {color:white; font-size:2.25rem; margin:0 0 8px 0; font-weight:800;}
.hero p {color:#d9e8ff; font-size:1rem; margin:0; max-width:760px;}
.section-title {font-size:1.25rem; font-weight:800; color:#f0e5ff; margin:8px 0 12px;}
.info-card {background:#170f24; border:1px solid #48265f; border-radius:16px; padding:18px 20px; height:100%;}
.info-card h3 {font-size:1rem; color:#f0e5ff; margin:0 0 8px;}
.info-card p {color:#c1a9d8; margin:0; font-size:.92rem;}
.pill {display:inline-block; background:#e8f1ff; color:#1c5ac7; border-radius:30px; padding:5px 11px; font-size:.78rem; font-weight:700;}
.small-note {font-size:.8rem; color:#718096;}
/* Dashboard layout */
.dashboard-welcome {display:flex; align-items:flex-end; justify-content:space-between; gap:18px; flex-wrap:wrap; margin:4px 0 22px; padding:4px 0 10px;}
.dashboard-eyebrow {font-size:.76rem; letter-spacing:.13em; font-weight:800; color:#c084fc; margin-bottom:10px;}
.dashboard-welcome h1 {font-size:2.35rem; line-height:1.12; color:#f4eaff; margin:0 0 9px; font-weight:800;}
.dashboard-welcome p {color:#c9bbd8; margin:0; font-size:.98rem;}
.dashboard-status {display:inline-flex; align-items:center; gap:9px; padding:9px 13px; border:1px solid #56356d; border-radius:30px; background:#170f24; color:#e7d6f7; font-size:.75rem; font-weight:800; letter-spacing:.06em;}
.status-dot {width:8px; height:8px; display:inline-block; border-radius:50%; background:#4ade80; box-shadow:0 0 10px #4ade80;}
.kpi-card {min-height:142px; height:100%; padding:18px 19px; border:1px solid #49305e; border-radius:16px; background:linear-gradient(145deg,#1c1229,#140d20); box-shadow:0 8px 24px rgba(0,0,0,.16);}
.kpi-top {display:flex; align-items:center; justify-content:space-between; gap:8px; color:#c8b5dc; font-size:.72rem; font-weight:800; letter-spacing:.055em;}
.kpi-icon {display:grid; place-items:center; width:30px; height:30px; border-radius:9px; color:#e9b5ff; background:#38204b; font-size:1.1rem;}
.kpi-value {color:#fff2ff; font-size:2.15rem; line-height:1.3; font-weight:800; margin:12px 0 4px;}
.kpi-value small {font-size:.9rem; color:#d9b8ee; font-weight:700;}
.kpi-foot {color:#aa98bd; font-size:.82rem;}
.dashboard-section-heading {font-size:1.12rem; font-weight:800; color:#f1e5ff; margin:27px 0 13px;}
.dashboard-panel {background:#160e22; border:1px solid #402951; border-radius:17px; padding:17px 18px 13px; min-height:100%; box-shadow:0 7px 22px rgba(0,0,0,.13);}
.panel-heading {font-size:1rem; font-weight:800; color:#f2e7ff; margin-bottom:5px;}
.panel-subtitle {font-size:.82rem; color:#a995bd; margin-bottom:8px;}
.connection-rate {display:flex; justify-content:center; align-items:baseline; gap:8px; margin:0 0 5px; color:#c9b6dc; font-size:.88rem;}
.connection-rate strong {font-size:1.8rem; color:#f0abfc; font-weight:800;}
.quick-action {height:100%; min-height:130px; padding:17px; margin-bottom:10px; border-radius:15px; border:1px solid #49305e; background:#170f24;}
.quick-action b {display:block; color:#f2e7ff; margin:9px 0 5px;}
.quick-action p {color:#b9a8ca; font-size:.84rem; margin:0; line-height:1.5;}
.quick-icon {display:grid; place-items:center; width:34px; height:34px; border-radius:10px; background:#38204b; color:#e8b5ff; font-size:1.15rem;}
.map-legend {display:flex; flex-wrap:wrap; gap:12px; color:#c9b8dc; font-size:.75rem; padding:10px 2px 0;}
.prototype-note {margin-top:20px; padding:12px 15px; border:1px solid #4c3560; border-radius:12px; background:#160e22; color:#bba9ca; font-size:.78rem; letter-spacing:.025em;}
div[data-testid="stDataFrame"] {border:1px solid #49305e; border-radius:12px; overflow:hidden;}
div[data-testid="stDataFrame"] * {color:#eee7ff;}
</style>
""", unsafe_allow_html=True)

# ---------------- DATA ----------------
def sample_data(lat, lon):
    institutions = pd.DataFrame([
        {"name":"Green Valley School","type":"School","lat":lat+0.0060,"lon":lon+0.0040,"bandwidth":50,"has_connection":True},
        {"name":"Community College","type":"College","lat":lat-0.0040,"lon":lon+0.0080,"bandwidth":100,"has_connection":True},
        {"name":"Rural Community Centre","type":"Community Centre","lat":lat+0.0020,"lon":lon-0.0070,"bandwidth":30,"has_connection":False},
        {"name":"Public Learning Hub","type":"Learning Centre","lat":lat-0.0080,"lon":lon-0.0030,"bandwidth":40,"has_connection":False},
    ])
    assets = pd.DataFrame([
        {"name":"Fiber Node F-01","kind":"Fiber node","lat":lat+0.0055,"lon":lon+0.0035,"capacity":250,"monthly_cost":4500,"setup_cost":18000},
        {"name":"Wireless Tower T-01","kind":"Wireless tower","lat":lat-0.0035,"lon":lon+0.0070,"capacity":180,"monthly_cost":3200,"setup_cost":12000},
        {"name":"Fiber Access Point F-02","kind":"Fiber access point","lat":lat-0.0065,"lon":lon-0.0025,"capacity":120,"monthly_cost":2800,"setup_cost":10000},
    ])
    return institutions, assets

if "center" not in st.session_state: st.session_state.center=(30.7333,76.7794)
if "institutions" not in st.session_state: st.session_state.institutions,st.session_state.assets=sample_data(*st.session_state.center)
if "results" not in st.session_state: st.session_state.results=None

def money(x): return f"₹{x:,.0f}"


def create_proposal_pdf(institutions, nearest, cost_rows, best, individual_cost, total_demand):
    """Build a concise institution-ready PDF proposal from the current planning results."""
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer, pagesize=A4, rightMargin=38, leftMargin=38,
        topMargin=38, bottomMargin=38
    )
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name="CNTitle", parent=styles["Title"], textColor=colors.HexColor("#17365F"),
        fontName="Helvetica-Bold", fontSize=22, leading=26, alignment=TA_LEFT, spaceAfter=6
    ))
    styles.add(ParagraphStyle(
        name="CNSub", parent=styles["Normal"], textColor=colors.HexColor("#52647D"),
        fontSize=9, leading=13, spaceAfter=12
    ))
    styles.add(ParagraphStyle(
        name="CNHead", parent=styles["Heading2"], textColor=colors.HexColor("#214FC6"),
        fontSize=13, leading=16, spaceBefore=12, spaceAfter=7
    ))
    styles.add(ParagraphStyle(
        name="CNBody", parent=styles["BodyText"], fontSize=9, leading=13,
        textColor=colors.HexColor("#26354D")
    ))

    story = [
        Paragraph("CommunityNet", styles["CNTitle"]),
        Paragraph("Community Broadband Infrastructure-Sharing Proposal", styles["CNSub"]),
        Paragraph("Plan together. Connect affordably.", styles["Heading3"]),
        Paragraph(
            "This planning report summarizes a sample-data assessment of nearby broadband "
            "infrastructure, combined bandwidth demand, scenario feasibility and indicative "
            "cost allocation. It is intended for discussion and preliminary planning.",
            styles["CNBody"]
        ),
        Paragraph("1. Planning overview", styles["CNHead"])
    ]
    overview = [
        ["Institutions assessed", str(len(institutions))],
        ["Combined bandwidth demand", f"{total_demand:,.0f} Mbps"],
        ["Recommended sharing model", str(best["Scenario"])],
        ["Modelled network capacity", f'{best["Capacity (Mbps)"]:,.0f} Mbps'],
        ["Estimated first-year savings", f'{best["Estimated savings (%)"]:.1f}%'],
    ]
    t = Table(overview, colWidths=[210, 285])
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(0,-1),colors.HexColor("#EEF3FF")),
        ("TEXTCOLOR",(0,0),(-1,-1),colors.HexColor("#26354D")),
        ("FONTNAME",(0,0),(0,-1),"Helvetica-Bold"),
        ("FONTNAME",(1,0),(1,-1),"Helvetica"),
        ("FONTSIZE",(0,0),(-1,-1),9),
        ("GRID",(0,0),(-1,-1),.35,colors.HexColor("#D8E1F0")),
        ("PADDING",(0,0),(-1,-1),7),
        ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
    ]))
    story.extend([t, Paragraph("2. Nearby infrastructure assessment", styles["CNHead"])])
    nearest_data=[["Institution","Nearest asset","Asset type","Distance","Demand"]]
    for _, row in nearest.iterrows():
        nearest_data.append([
            str(row["Institution"]), str(row["Nearest asset"]), str(row["Type"]),
            f'{float(row["Distance (km)"]):.2f} km', f'{int(row["Demand (Mbps)"])} Mbps'
        ])
    nt=Table(nearest_data, colWidths=[115,120,105,65,75], repeatRows=1)
    nt.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#214FC6")),
        ("TEXTCOLOR",(0,0),(-1,0),colors.white),
        ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),
        ("FONTSIZE",(0,0),(-1,-1),7.2),
        ("GRID",(0,0),(-1,-1),.35,colors.HexColor("#D8E1F0")),
        ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#F7F8FC")]),
        ("PADDING",(0,0),(-1,-1),5),
        ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
    ]))
    story.extend([nt, Paragraph("3. Indicative cost-sharing allocation", styles["CNHead"])])
    money_data=[["Institution","Demand share","Monthly share","Setup share","First-year share"]]
    for _, row in cost_rows.iterrows():
        money_data.append([
            str(row["Institution"]), f'{float(row["Demand share (%)"]):.1f}%',
            f'Rs. {float(row["Monthly contribution (₹)"]):,.0f}',
            f'Rs. {float(row["Setup contribution (₹)"]):,.0f}',
            f'Rs. {float(row["First-year contribution (₹)"]):,.0f}'
        ])
    mt=Table(money_data, colWidths=[120,75,95,90,100], repeatRows=1)
    mt.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#214FC6")),
        ("TEXTCOLOR",(0,0),(-1,0),colors.white),
        ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),
        ("FONTSIZE",(0,0),(-1,-1),7.2),
        ("GRID",(0,0),(-1,-1),.35,colors.HexColor("#D8E1F0")),
        ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#F7F8FC")]),
        ("PADDING",(0,0),(-1,-1),5),
        ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
    ]))
    story.extend([
        mt,
        Paragraph("4. Cost comparison", styles["CNHead"]),
        Paragraph(
            f'Estimated separate-connection first-year cost: Rs. {individual_cost:,.0f}. '
            f'Recommended shared first-year cost: Rs. {float(best["First-year cost"]):,.0f}. '
            f'Indicative savings: {float(best["Estimated savings (%)"]):.1f}%. '
            f'Shared setup cost: Rs. {float(best["Setup cost"]):,.0f}; '
            f'monthly shared cost: Rs. {float(best["Monthly cost"]):,.0f}.',
            styles["CNBody"]
        ),
        Paragraph("5. Assumptions and limitations", styles["CNHead"]),
        Paragraph(
            "All infrastructure records, distances, capacities, coverage radii and costs in this "
            "hackathon prototype are simulated or illustrative sample assumptions. Nearest-asset "
            "distances are proximity estimates, not surveyed cable routes. The report does not "
            "confirm live ISP availability, provider quotations, right-of-way permissions, "
            "infrastructure-owner consent or engineering feasibility. Contributions are allocated "
            "in proportion to required bandwidth and should be reviewed and agreed by participating "
            "institutions before implementation.",
            styles["CNBody"]
        ),
        Spacer(1,10),
        Paragraph("Generated by CommunityNet · Hackathon planning prototype", styles["CNSub"])
    ])
    doc.build(story)
    return buffer.getvalue()

def nearest_assets(inst, assets):
    out=[]
    for _, row in inst.iterrows():
        distances=assets.apply(lambda a: geodesic((row.lat,row.lon),(a.lat,a.lon)).km,axis=1)
        idx=distances.idxmin()
        asset=assets.loc[idx]
        out.append({"Institution":row["name"],"Nearest asset":asset["name"],"Type":asset["kind"],
                    "Distance (km)":round(float(distances.loc[idx]),2),"Demand (Mbps)":int(row.bandwidth)})
    return pd.DataFrame(out)

def calculate(inst, assets):
    nearest=nearest_assets(inst,assets)
    demand=float(inst.bandwidth.sum())
    farthest=float(nearest["Distance (km)"].max()) if len(nearest) else 0
    individual= len(inst)*25000 + len(inst)*5000*12
    options=[
        ("Shared fiber backbone","Existing fiber nodes form the shared backbone.",32000,10500,250,3.0,.95),
        ("Hybrid fiber + wireless","Fiber backhaul connects institutions through wireless last-mile links.",26000,8500,200,5.0,.90),
        ("Shared wireless access","Shared wireless access points serve institutions within the modelled radius.",18000,7800,150,4.0,.82)
    ]
    rows=[]
    for name,desc,setup,monthly,capacity,radius,reliability in options:
        cap_ok=capacity>=demand; cov_ok=farthest<=radius; feasible=cap_ok and cov_ok
        year1=setup+monthly*12
        savings=(individual-year1)/individual*100 if individual else 0
        cost_score=max(0,1-year1/max(individual,1))
        score=(.50*cost_score+.25*min(capacity/max(demand,1),1)+.25*reliability)*100
        rows.append({"Scenario":name,"Description":desc,"Setup cost":setup,"Monthly cost":monthly,
                     "First-year cost":year1,"Capacity (Mbps)":capacity,"Coverage radius (km)":radius,
                     "Farthest institution (km)":round(farthest,2),"Capacity check":"Pass" if cap_ok else "Fail",
                     "Coverage check":"Pass" if cov_ok else "Fail","Feasible":"Yes" if feasible else "No",
                     "Estimated savings (%)":round(savings,1),"Score":round(score,1) if feasible else 0})
    return pd.DataFrame(rows).sort_values(["Feasible","Score"],ascending=[False,False]),nearest,individual

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("## 🌐 CommunityNet")
    st.caption("COMMUNITY BROADBAND PLANNER")
    st.markdown("---")
    if "workspace_page" not in st.session_state:
        st.session_state.workspace_page = "Overview"
    page=st.radio(
        "WORKSPACE",
        ["Overview","Find Infrastructure","Institutions","Sharing Planner","About"],
        key="workspace_page",
        label_visibility="visible"
    )
    st.markdown("---")
    st.markdown("**Hackathon prototype**")
    st.caption("Sample infrastructure and illustrative cost assumptions.")
    st.markdown("<div style='height:110px'></div><span class='pill'>CHALLENGE 08</span>",unsafe_allow_html=True)

inst=st.session_state.institutions
assets=st.session_state.assets

# ---------------- TOP HEADER ----------------
st.markdown("""
<div class="hero">
  <div class="pill">COMMUNITY CONNECTIVITY · CHALLENGE 08</div>
  <h1>Plan together. Connect affordably.</h1>
  <p>Explore nearby broadband infrastructure, evaluate sharing opportunities, and compare network reach, capacity and estimated costs for community institutions.</p>
</div>
""",unsafe_allow_html=True)

if page=="Overview":
    total_demand = float(inst["bandwidth"].sum())
    connected_count = int(inst["has_connection"].sum())
    unconnected_count = int((~inst["has_connection"]).sum())
    connection_rate = (connected_count / len(inst) * 100) if len(inst) else 0

    st.markdown("""
    <div class="dashboard-welcome">
      <div>
        <div class="dashboard-eyebrow">COMMUNITYNET CONTROL CENTER</div>
        <h1>Connectivity overview</h1>
        <p>Monitor participating institutions, bandwidth demand and nearby shared-infrastructure opportunities.</p>
      </div>
      <div class="dashboard-status"><span class="status-dot"></span> PLANNING WORKSPACE</div>
    </div>
    """, unsafe_allow_html=True)

    k1,k2,k3,k4 = st.columns(4, gap="medium")
    with k1:
        st.markdown(f"""<div class="kpi-card"><div class="kpi-top"><span>PARTICIPATING SITES</span><span class="kpi-icon">⌂</span></div><div class="kpi-value">{len(inst)}</div><div class="kpi-foot">Institutions in this plan</div></div>""", unsafe_allow_html=True)
    with k2:
        st.markdown(f"""<div class="kpi-card"><div class="kpi-top"><span>TOTAL BANDWIDTH</span><span class="kpi-icon">↗</span></div><div class="kpi-value">{total_demand:,.0f}<small> Mbps</small></div><div class="kpi-foot">Combined estimated demand</div></div>""", unsafe_allow_html=True)
    with k3:
        st.markdown(f"""<div class="kpi-card"><div class="kpi-top"><span>INFRASTRUCTURE ASSETS</span><span class="kpi-icon">⌁</span></div><div class="kpi-value">{len(assets)}</div><div class="kpi-foot">Sample nearby network assets</div></div>""", unsafe_allow_html=True)
    with k4:
        st.markdown(f"""<div class="kpi-card"><div class="kpi-top"><span>NOT YET CONNECTED</span><span class="kpi-icon">◎</span></div><div class="kpi-value">{unconnected_count}</div><div class="kpi-foot">Sites to prioritize</div></div>""", unsafe_allow_html=True)

    st.markdown("<div class='dashboard-section-heading'>Network overview</div>", unsafe_allow_html=True)
    map_col, analytics_col = st.columns([1.45, 1], gap="medium")

    with map_col:
        st.markdown(
            "<div class='dashboard-panel'><div class='panel-heading'>⌖ Institution & infrastructure map</div>"
            "<div class='panel-subtitle'>Participating sites, nearby sample assets and illustrative nearest-asset links</div>",
            unsafe_allow_html=True
        )

        dash_institutions = inst.copy()
        dash_institutions["position"] = dash_institutions.apply(
            lambda r: [float(r["lon"]), float(r["lat"])], axis=1
        )
        dash_institutions["label"] = dash_institutions["name"]

        dash_assets = assets.copy()
        dash_assets["position"] = dash_assets.apply(
            lambda r: [float(r["lon"]), float(r["lat"])], axis=1
        )
        dash_assets["label"] = dash_assets["name"]

        dash_links = []
        for _, institution in inst.iterrows():
            distances = assets.apply(
                lambda asset: geodesic(
                    (institution.lat, institution.lon),
                    (asset.lat, asset.lon)
                ).km,
                axis=1
            )
            nearest_asset = assets.loc[distances.idxmin()]
            dash_links.append({
                "path": [
                    [float(institution.lon), float(institution.lat)],
                    [float(nearest_asset.lon), float(nearest_asset.lat)]
                ],
                "name": f'{institution["name"]} → {nearest_asset["name"]}'
            })
        dash_link_frame = pd.DataFrame(dash_links)

        dash_layers = [
            pdk.Layer(
                "PathLayer", data=dash_link_frame, get_path="path",
                get_color=[55, 125, 220, 190], width_min_pixels=2,
                get_width=3, pickable=True
            ),
            pdk.Layer(
                "ScatterplotLayer", data=dash_institutions,
                get_position="position", get_radius=55,
                radius_min_pixels=5, radius_max_pixels=10,
                get_fill_color=[40, 125, 220, 255],
                get_line_color=[255, 255, 255, 255],
                line_width_min_pixels=1, stroked=True, pickable=True
            ),
            pdk.Layer(
                "ScatterplotLayer", data=dash_assets,
                get_position="position", get_radius=48,
                radius_min_pixels=5, radius_max_pixels=10,
                get_fill_color=[35, 170, 95, 255],
                get_line_color=[255, 255, 255, 255],
                line_width_min_pixels=1, stroked=True, pickable=True
            ),
            pdk.Layer(
                "ScatterplotLayer",
                data=pd.DataFrame([{
                    "position": [float(st.session_state.center[1]), float(st.session_state.center[0])]
                }]),
                get_position="position", get_radius=85,
                radius_min_pixels=8, radius_max_pixels=14,
                get_fill_color=[220, 65, 55, 255],
                get_line_color=[255, 255, 255, 255],
                line_width_min_pixels=2, stroked=True
            )
        ]
        dash_deck = pdk.Deck(
            layers=dash_layers,
            initial_view_state=pdk.ViewState(
                latitude=float(st.session_state.center[0]),
                longitude=float(st.session_state.center[1]),
                zoom=13.3, pitch=0, bearing=0
            ),
            map_style="https://basemaps.cartocdn.com/gl/voyager-gl-style/style.json",
            tooltip={"text": "{name}"}
        )
        st.pydeck_chart(dash_deck, use_container_width=True, height=420)
        st.markdown(
            "<div class='map-legend'><span>🔴 Selected location</span><span>🔵 Institutions</span>"
            "<span>🟢 Infrastructure</span><span>🔹 Nearest-asset link</span></div></div>",
            unsafe_allow_html=True
        )

    with analytics_col:
        st.markdown(
            "<div class='dashboard-panel'><div class='panel-heading'>◉ Connection status</div>"
            "<div class='panel-subtitle'>Current sample institution mix</div>",
            unsafe_allow_html=True
        )
        status_data = pd.DataFrame({
            "Status": ["Connected", "Needs connection"],
            "Institutions": [connected_count, unconnected_count]
        })
        donut = px.pie(
            status_data, names="Status", values="Institutions", hole=.72,
            color="Status",
            color_discrete_map={"Connected": "#a855f7", "Needs connection": "#e9a8fa"}
        )
        donut.update_traces(textinfo="none", hovertemplate="%{label}: %{value}<extra></extra>")
        donut.update_layout(
            height=190, margin=dict(l=4, r=4, t=0, b=0),
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#eee7ff", family="DM Sans, sans-serif", size=11),
            showlegend=True,
            legend=dict(orientation="v", x=1.0, y=.5, xanchor="left",
                        font=dict(color="#e8dcf3", size=10))
        )
        st.plotly_chart(donut, use_container_width=True, config={"displayModeBar": False})
        st.markdown(
            f"<div class='connection-rate'><strong>{connection_rate:.0f}%</strong>"
            f"<span>connected · {connected_count} of {len(inst)} institutions</span></div></div>",
            unsafe_allow_html=True
        )

        st.markdown(
            "<div class='dashboard-panel' style='margin-top:14px'>"
            "<div class='panel-heading'>⌁ Institution bandwidth demand</div>"
            "<div class='panel-subtitle'>Estimated requirement by participating site</div>",
            unsafe_allow_html=True
        )
        demand_chart = inst[["name", "bandwidth"]].rename(
            columns={"name": "Institution", "bandwidth": "Demand (Mbps)"}
        ).sort_values("Demand (Mbps)", ascending=True)
        bar = px.bar(
            demand_chart, x="Demand (Mbps)", y="Institution",
            orientation="h", text="Demand (Mbps)", color="Demand (Mbps)",
            color_continuous_scale=["#56318f", "#a855f7", "#e879f9"]
        )
        bar.update_traces(textposition="outside", cliponaxis=False)
        bar.update_layout(
            height=245, margin=dict(l=8, r=35, t=5, b=5),
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#eee7ff", family="DM Sans, sans-serif", size=10),
            coloraxis_showscale=False,
            xaxis=dict(showgrid=True, gridcolor="rgba(190,150,225,.16)",
                       zeroline=False, title="Mbps",
                       tickfont=dict(color="#e6d9f2", size=9)),
            yaxis=dict(title="", showgrid=False,
                       tickfont=dict(color="#f0e5ff", size=9), automargin=True)
        )
        st.plotly_chart(bar, use_container_width=True, config={"displayModeBar": False})
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='dashboard-section-heading'>Infrastructure inventory</div>", unsafe_allow_html=True)
    inventory = assets[["name", "kind", "capacity", "monthly_cost"]].rename(
        columns={
            "name": "Asset",
            "kind": "Type",
            "capacity": "Capacity (Mbps)",
            "monthly_cost": "Monthly cost (₹)"
        }
    )
    st.dataframe(inventory, use_container_width=True, hide_index=True)

    st.markdown("<div class='dashboard-section-heading'>Institution directory</div>", unsafe_allow_html=True)
    directory = inst[["name","type","bandwidth","has_connection"]].copy()
    directory["Status"] = np.where(directory["has_connection"], "Connected", "Needs connection")
    directory = directory.rename(columns={"name":"Institution","type":"Category","bandwidth":"Demand (Mbps)"})
    directory = directory[["Institution","Category","Demand (Mbps)","Status"]]
    st.dataframe(directory, use_container_width=True, hide_index=True)

    st.markdown("<div class='dashboard-section-heading'>Quick actions</div>", unsafe_allow_html=True)
    qa1,qa2,qa3 = st.columns(3, gap="medium")
    with qa1:
        st.markdown("<div class='quick-action'><div class='quick-icon'>⌖</div><b>Find infrastructure</b><p>Explore nearby sample fiber nodes and wireless assets on the map.</p></div>", unsafe_allow_html=True)
        if st.button("Open infrastructure map →", key="qa_map", use_container_width=True):
            st.session_state.workspace_page = "Find Infrastructure"
            st.rerun()
    with qa2:
        st.markdown("<div class='quick-action'><div class='quick-icon'>＋</div><b>Add an institution</b><p>Register a participating site and enter its bandwidth requirement.</p></div>", unsafe_allow_html=True)
        if st.button("Manage institutions →", key="qa_institutions", use_container_width=True):
            st.session_state.workspace_page = "Institutions"
            st.rerun()
    with qa3:
        st.markdown("<div class='quick-action'><div class='quick-icon'>₹</div><b>Plan shared costs</b><p>Compare feasible sharing models and estimate fair contributions.</p></div>", unsafe_allow_html=True)
        if st.button("Open sharing planner →", key="qa_planner", use_container_width=True):
            st.session_state.workspace_page = "Sharing Planner"
            st.rerun()

    st.markdown("<div class='prototype-note'>DEMO DATA NOTICE · Institution locations, infrastructure records, capacity and cost figures are illustrative sample assumptions for this hackathon prototype.</div>", unsafe_allow_html=True)

elif page=="Find Infrastructure":
    st.markdown('<div class="section-title">Discover nearby broadband infrastructure</div>',unsafe_allow_html=True)
    st.info("Infrastructure records and dashed connection links are simulated planning data for the hackathon demo, not verified live ISP availability or surveyed cable routes.")
    qcol,gcol=st.columns([3,1])
    with qcol: query=st.text_input("Search institution locality, address or PIN code",placeholder="e.g. Sector 15, Chandigarh")
    with gcol:
        st.write("")
        if st.button("Search location",type="primary",use_container_width=True):
            if query.strip():
                try:
                    result=Nominatim(user_agent="communitynet_demo").geocode(query,timeout=8)
                    if result:
                        st.session_state.center=(result.latitude,result.longitude)
                        st.session_state.institutions,st.session_state.assets=sample_data(*st.session_state.center)
                        st.session_state.results=None
                        st.success(f"Location set: {result.address}")
                        st.rerun()
                    else: st.error("Location not found. Try a more specific address.")
                except Exception: st.error("Search unavailable. Check internet and try again.")
    try:
        from streamlit_geolocation import streamlit_geolocation
        gps=streamlit_geolocation()
        if gps and gps.get("latitude") is not None:
            st.caption(f"GPS detected: {gps['latitude']:.5f}, {gps['longitude']:.5f}")
            if st.button("Use detected GPS location"):
                st.session_state.center=(float(gps["latitude"]),float(gps["longitude"]))
                st.session_state.institutions,st.session_state.assets=sample_data(*st.session_state.center)
                st.session_state.results=None
                st.rerun()
    except Exception: st.caption("GPS helper unavailable; manual location search is available.")
    center=st.session_state.center

    # Original 2D stock street-map view (no tint or 3D geometry).
    institution_points = st.session_state.institutions.copy()
    institution_points["position"] = institution_points.apply(
        lambda r: [float(r["lon"]), float(r["lat"])], axis=1
    )
    institution_points["label"] = institution_points["name"]
    institution_points["marker_color"] = [[40, 155, 220, 255]] * len(institution_points)

    asset_points = st.session_state.assets.copy()
    asset_points["position"] = asset_points.apply(
        lambda r: [float(r["lon"]), float(r["lat"])], axis=1
    )
    asset_points["label"] = asset_points["name"]
    asset_points["marker_color"] = [[65, 175, 105, 255]] * len(asset_points)

    link_rows = []
    for _, institution in st.session_state.institutions.iterrows():
        distances = st.session_state.assets.apply(
            lambda asset: geodesic(
                (institution.lat, institution.lon),
                (asset.lat, asset.lon)
            ).km,
            axis=1
        )
        nearest_asset = st.session_state.assets.loc[distances.idxmin()]
        link_rows.append({
            "path": [
                [float(institution.lon), float(institution.lat)],
                [float(nearest_asset.lon), float(nearest_asset.lat)]
            ],
            "name": f'{institution["name"]} → {nearest_asset["name"]}',
            "distance": f'{float(distances.min()):.2f} km'
        })
    links = pd.DataFrame(link_rows)

    selected = pd.DataFrame([{
        "position": [float(center[1]), float(center[0])],
        "label": "Selected planning location"
    }])

    layers = [
        pdk.Layer(
            "PathLayer",
            data=links,
            get_path="path",
            get_color=[55, 125, 220, 210],
            width_min_pixels=2,
            get_width=4,
            pickable=True,
            auto_highlight=True,
        ),
        pdk.Layer(
            "ScatterplotLayer",
            data=institution_points,
            get_position="position",
            get_radius=55,
            radius_min_pixels=5,
            radius_max_pixels=10,
            get_fill_color=[40, 155, 220, 255],
            get_line_color=[255, 255, 255, 255],
            line_width_min_pixels=1.5,
            stroked=True,
            pickable=True,
        ),
        pdk.Layer(
            "ScatterplotLayer",
            data=asset_points,
            get_position="position",
            get_radius=48,
            radius_min_pixels=5,
            radius_max_pixels=10,
            get_fill_color=[65, 175, 105, 255],
            get_line_color=[255, 255, 255, 255],
            line_width_min_pixels=1.5,
            stroked=True,
            pickable=True,
        ),
        pdk.Layer(
            "ScatterplotLayer",
            data=selected,
            get_position="position",
            get_radius=85,
            radius_min_pixels=8,
            radius_max_pixels=14,
            get_fill_color=[220, 65, 55, 255],
            get_line_color=[255, 255, 255, 255],
            line_width_min_pixels=2,
            stroked=True,
            pickable=True,
        ),
        pdk.Layer(
            "TextLayer",
            data=institution_points,
            get_position="position",
            get_text="label",
            get_size=12,
            get_color=[30, 45, 65, 255],
            get_pixel_offset=[0, -22],
            get_text_anchor="middle",
            get_alignment_baseline="bottom",
            pickable=False,
        ),
        pdk.Layer(
            "TextLayer",
            data=asset_points,
            get_position="position",
            get_text="label",
            get_size=11,
            get_color=[35, 70, 55, 255],
            get_pixel_offset=[0, 20],
            get_text_anchor="middle",
            get_alignment_baseline="top",
            pickable=False,
        ),
    ]

    view_state = pdk.ViewState(
        latitude=float(center[0]),
        longitude=float(center[1]),
        zoom=13.9,
        pitch=0,
        bearing=0,
    )
    deck = pdk.Deck(
        layers=layers,
        initial_view_state=view_state,
        map_style="https://basemaps.cartocdn.com/gl/voyager-gl-style/style.json",
        tooltip={
            "html": "<b>{name}</b><br/>{label}<br/>Demand: {bandwidth} Mbps<br/>Capacity: {capacity} Mbps",
            "style": {
                "backgroundColor": "#ffffff",
                "color": "#243247",
                "border": "1px solid #cbd5e1",
                "borderRadius": "8px",
            },
        },
    )
    st.pydeck_chart(deck, use_container_width=True, height=510)
    st.markdown(
        "<div style='display:flex;gap:18px;flex-wrap:wrap;color:#64748b;font-size:.84rem;margin-top:-8px'>"
        "<span>🔴 Selected location</span><span>🔵 Institutions</span>"
        "<span>🟢 Infrastructure assets</span><span>🔹 Blue links = illustrative nearest-asset connections</span>"
        "</div>",
        unsafe_allow_html=True,
    )
    st.caption(
        "Standard colorful 2D road basemap with familiar street-map styling. Link lines show straight-line proximity only; "
        "they are not surveyed fiber routes or installation plans."
    )

    st.markdown('<div class="section-title">Infrastructure inventory</div>',unsafe_allow_html=True)
    st.dataframe(assets[["name","kind","capacity","monthly_cost"]].rename(columns={"name":"Asset","kind":"Type","capacity":"Capacity (Mbps)","monthly_cost":"Illustrative monthly cost"}),use_container_width=True,hide_index=True)

elif page=="Institutions":
    st.markdown('<div class="section-title">Manage participating institutions</div>',unsafe_allow_html=True)
    st.write("Register a school, college or community facility and add its estimated bandwidth requirement.")
    with st.form("institution_form",clear_on_submit=True):
        x,y,z=st.columns([2,1,1])
        name=x.text_input("Institution name")
        kind=y.selectbox("Institution type",["School","College","Community Centre","Learning Centre","Other"])
        bw=z.number_input("Required Mbps",min_value=1,max_value=10000,value=30)
        connected=st.checkbox("Already has an internet connection")
        submit=st.form_submit_button("＋ Add institution",type="primary")
    if submit:
        if not name.strip(): st.error("Enter an institution name.")
        else:
            lat,lon=st.session_state.center
            new=pd.DataFrame([{"name":name.strip(),"type":kind,"lat":lat+np.random.uniform(-.01,.01),"lon":lon+np.random.uniform(-.01,.01),"bandwidth":bw,"has_connection":connected}])
            st.session_state.institutions=pd.concat([st.session_state.institutions,new],ignore_index=True)
            st.session_state.results=None
            st.success(f"{name} added to the planning dataset.")
            st.rerun()
    st.dataframe(st.session_state.institutions[["name","type","bandwidth","has_connection"]].rename(columns={"name":"Institution","type":"Type","bandwidth":"Demand (Mbps)","has_connection":"Connected"}),use_container_width=True,hide_index=True)

elif page=="Sharing Planner":
    st.markdown('<div class="section-title">Compare infrastructure-sharing scenarios</div>',unsafe_allow_html=True)
    demand=float(st.session_state.institutions.bandwidth.sum())
    x,y=st.columns([1,1])
    x.metric("Combined bandwidth demand",f"{demand:.0f} Mbps")
    y.metric("Institutions in plan",len(st.session_state.institutions))
    if st.button("Generate sharing scenarios",type="primary"):
        st.session_state.results=calculate(st.session_state.institutions,st.session_state.assets)
    if st.session_state.results:
        df,nearest,individual=st.session_state.results
        st.markdown('<div class="section-title">Nearest infrastructure by institution</div>',unsafe_allow_html=True)
        st.dataframe(nearest,use_container_width=True,hide_index=True)
        st.markdown('<div class="section-title">Scenario feasibility and cost</div>',unsafe_allow_html=True)
        show=df[["Scenario","Setup cost","Monthly cost","First-year cost","Capacity (Mbps)","Capacity check","Coverage check","Feasible","Estimated savings (%)"]].copy()
        st.dataframe(show,use_container_width=True,hide_index=True)
        feasible=df[df.Feasible=="Yes"]
        if len(feasible):
            best=feasible.iloc[0]
            st.markdown(f'<div class="info-card" style="border-left:5px solid #16a085;margin:18px 0"><span class="pill">RECOMMENDED OPTION</span><h2 style="color:#17365f;margin:12px 0 4px">{best["Scenario"]}</h2><p>{best["Description"]}</p></div>',unsafe_allow_html=True)
            a,b,c=st.columns(3)
            a.metric("Estimated first-year savings",f'{best["Estimated savings (%)"]}%')
            b.metric("Shared setup cost",money(best["Setup cost"]))
            c.metric("Shared monthly cost",money(best["Monthly cost"]))
            chart=pd.DataFrame({"Model":["Separate connections",best["Scenario"]],"First-year cost":[individual,best["First-year cost"]]})
            fig=px.bar(chart,x="Model",y="First-year cost",text_auto=".2s",color="Model",color_discrete_sequence=["#2463eb","#65b6e8"])
            fig.update_layout(showlegend=False,margin=dict(t=25,b=10,l=10,r=10),paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="white",yaxis_title="Estimated cost (₹)")
            st.plotly_chart(fig,use_container_width=True)

            # ---------------- FAIR COST-SHARING ----------------
            st.markdown('<div class="section-title">Fair cost-sharing by institution</div>',unsafe_allow_html=True)
            st.write("The shared setup and recurring costs are allocated in proportion to each institution's required bandwidth.")
            cost_rows = st.session_state.institutions[["name","type","bandwidth"]].copy()
            total_demand = float(cost_rows["bandwidth"].sum())
            cost_rows["Demand share (%)"] = cost_rows["bandwidth"] / total_demand * 100 if total_demand else 0
            cost_rows["Monthly contribution (₹)"] = cost_rows["Demand share (%)"] / 100 * float(best["Monthly cost"])
            cost_rows["Setup contribution (₹)"] = cost_rows["Demand share (%)"] / 100 * float(best["Setup cost"])
            cost_rows["First-year contribution (₹)"] = cost_rows["Setup contribution (₹)"] + 12 * cost_rows["Monthly contribution (₹)"]
            cost_rows = cost_rows.rename(columns={
                "name":"Institution","type":"Institution type","bandwidth":"Required bandwidth (Mbps)"
            })
            display_costs = cost_rows.copy()
            display_costs["Demand share (%)"] = display_costs["Demand share (%)"].map(lambda v: f"{v:.1f}%")
            for money_col in ["Monthly contribution (₹)","Setup contribution (₹)","First-year contribution (₹)"]:
                display_costs[money_col] = display_costs[money_col].map(lambda v: f"₹{v:,.0f}")
            st.dataframe(display_costs,use_container_width=True,hide_index=True)

            cost_left,cost_right = st.columns([1.1,1])
            with cost_left:
                share_fig = px.pie(
                    cost_rows, names="Institution",
                    values="Monthly contribution (₹)", hole=.58,
                    color_discrete_sequence=["#2454D6","#6F91E8","#A9BCEB","#D8E1F7"]
                )
                share_fig.update_layout(
                    title="Monthly contribution split",
                    margin=dict(t=45,b=10,l=5,r=5),
                    paper_bgcolor="rgba(0,0,0,0)",
                    font_color="#26354D",
                    legend_title_text=""
                )
                st.plotly_chart(share_fig,use_container_width=True)
            with cost_right:
                st.metric("Total shared monthly cost",money(best["Monthly cost"]))
                st.metric("Total shared setup cost",money(best["Setup cost"]))
                st.metric("Total first-year shared cost",money(best["First-year cost"]))
                st.caption("Each institution's share is proportional to its bandwidth requirement. Amounts are illustrative and can be negotiated by participating institutions.")

            csv_data = cost_rows.to_csv(index=False).encode("utf-8-sig")
            st.download_button(
                "Download institution-wise cost report (CSV)",
                data=csv_data,
                file_name="communitynet_cost_sharing_report.csv",
                mime="text/csv"
            )

            pdf_bytes = create_proposal_pdf(
                st.session_state.institutions, nearest, cost_rows, best, individual, demand
            )
            st.download_button(
                "Download institution proposal (PDF)",
                data=pdf_bytes,
                file_name="CommunityNet_Infrastructure_Sharing_Proposal.pdf",
                mime="application/pdf",
                type="primary"
            )

            st.markdown("**Why this option was selected**")
            st.write(f'- Capacity check: {best["Capacity (Mbps)"]} Mbps available for {demand:.0f} Mbps demand.')
            st.write(f'- Coverage check: modelled radius {best["Coverage radius (km)"]} km; farthest nearest-asset distance {best["Farthest institution (km)"]} km.')
            st.write(f'- Ranking score: {best["Score"]}/100 among feasible options.')
        else: st.warning("No scenario passes both capacity and coverage checks. Add capacity or revise the planning assumptions.")
        st.caption("All capacities, distances, coverage radii and costs are illustrative sample assumptions, not verified provider quotations or engineering surveys.")
    else: st.info("Generate scenarios to see the nearest assets, feasibility checks and recommended sharing model.")

elif page=="About":
    st.markdown('<div class="section-title">About CommunityNet</div>',unsafe_allow_html=True)
    st.markdown("""
    <div class="info-card">
    <span class="pill">IEEE COMMUNICATIONS SOCIETY · CHALLENGE 08</span>
    <h2 style="color:#17365f;margin-top:14px">Community Broadband Infrastructure-Sharing Planner</h2>
    <p>CommunityNet is a location-based decision-support prototype for schools, colleges and community centres. It helps institutions explore nearby infrastructure-sharing opportunities and compare estimated reach, capacity and cost.</p>
    </div>
    """,unsafe_allow_html=True)
    st.markdown("#### Prototype capabilities")
    st.markdown("- Manual locality search and optional device GPS.\n- Institution registration and bandwidth-demand inputs.\n- Map of sample institutions and infrastructure assets.\n- Nearest-asset distance calculations.\n- Shared fiber, hybrid and wireless scenario comparison.\n- Capacity and coverage feasibility checks.\n- Estimated first-year cost and savings comparison.")
    st.warning("Data transparency: infrastructure locations, capacities, coverage radii, reliability values and prices are simulated sample data. They do not represent live ISP inventory, verified coverage, engineering surveys or commercial quotations.")
    st.markdown("#### Production roadmap")
    st.markdown("Verified provider data · Infrastructure-owner permissions · Route surveys · Service-level agreements · Validated cost models · Security and access controls")
