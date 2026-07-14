"""
==========================================================
Reusable Footer
==========================================================
"""

import streamlit as st
from datetime import datetime
from zoneinfo import ZoneInfo

INDIA_TZ = ZoneInfo("Asia/Kolkata")

def get_current_time():
    return datetime.now(INDIA_TZ)


def show_footer():

    st.markdown("---")

    st.markdown(
        f"""
        <div style="
            text-align:center;
            padding:20px;
            color:#64748B;
            font-size:15px;
        ">

        <b>🚔 Chicago Crime Analytics</b><br>

        Business Intelligence Platform<br><br>

        Built using
        <b>Python • SQLite • Streamlit • Plotly</b><br><br>

        Version 1.0<br>

        Generated on
        {datetime.now(ZoneInfo("Asia/Kolkata")).strftime("%d %B %Y, %I:%M %p")}

        </div>
        """,
        unsafe_allow_html=True
    )
