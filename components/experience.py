import streamlit as st


def render_experience(data):
    experiences = data["experience"]

    st.markdown("""
    <div class="section-wrap">
      <div class="section-label">CAREER</div>
      <h2 class="section-heading">Work Experience</h2>
      <p class="section-sub">A journey built on delivery, impact and continuous growth</p>
    </div>
    """, unsafe_allow_html=True)

    for exp in experiences:
        color = exp.get("color", "#1a56db")

        # Metric pills HTML
        metric_pills = "".join([
            f'<div class="exp-metric"><div class="em-val" style="color:{color}">{m["value"]}</div><div class="em-label">{m["label"]}</div></div>'
            for m in exp.get("metrics", [])
        ])

        # Achievement rows
        ach_html = "".join([
            f'<div class="exp-ach"><span class="ach-dot" style="background:{color}"></span><span>{a}</span></div>'
            for a in exp["achievements"]
        ])

        st.markdown(f"""
        <div class="exp-card" style="border-top: 3px solid {color};">
          <div class="exp-card-top">
            <div class="exp-left">
              <div class="exp-company">{exp['company']}</div>
              <div class="exp-role">{exp['role']}</div>
              <div class="exp-meta">
                <span class="exp-dur">📅 {exp['duration']}</span>
                <span class="exp-loc">📍 {exp['location']}</span>
              </div>
            </div>
            <div class="exp-metrics-row">{metric_pills}</div>
          </div>
          <div class="exp-achievements">{ach_html}</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
