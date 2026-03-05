import streamlit as st

CAT_STYLE = {
    "Data Analytics":    {"bg": "#eff6ff", "accent": "#1a56db", "chip_bg": "#dbeafe", "chip_text": "#1e40af"},
    "Analytics & ML":    {"bg": "#f5f3ff", "accent": "#7c3aed", "chip_bg": "#ede9fe", "chip_text": "#5b21b6"},
    "Business Analysis": {"bg": "#fff7ed", "accent": "#d97706", "chip_bg": "#fef3c7", "chip_text": "#92400e"},
    "Automation":        {"bg": "#f0fdf4", "accent": "#0e9f6e", "chip_bg": "#d1fae5", "chip_text": "#065f46"},
}


def render_projects(data):
    projects = data["projects"]

    st.markdown("""
    <div class="section-wrap">
      <div class="section-label">PORTFOLIO</div>
      <h2 class="section-heading">Featured Projects</h2>
      <p class="section-sub">Real-world solutions delivering measurable business outcomes</p>
    </div>
    """, unsafe_allow_html=True)

    for i, project in enumerate(projects):
        s = CAT_STYLE.get(project.get("category", ""), {"bg": "#f8fafc", "accent": "#1a56db", "chip_bg": "#dbeafe", "chip_text": "#1e40af"})

        # Card header (always visible)
        st.markdown(f"""
        <div class="proj-header-card" style="border-left: 4px solid {s['accent']}; background:{s['bg']};">
          <div class="proj-meta">
            <span class="proj-cat-chip" style="background:{s['chip_bg']}; color:{s['chip_text']}">
              {project['icon']} {project['category']}
            </span>
          </div>
          <h3 class="proj-title">{project['title']}</h3>
          <p class="proj-subtitle">{project['subtitle']}</p>
        </div>
        """, unsafe_allow_html=True)

        with st.expander("View Full Details →", expanded=(i == 0)):
            c1, c2 = st.columns([3, 2])
            with c1:
                st.markdown(f"""
                <div class="proj-detail-block">
                  <div class="pd-label">🎯 Problem Statement</div>
                  <p class="pd-text">{project['problem']}</p>
                </div>
                <div class="proj-detail-block">
                  <div class="pd-label">💡 Key Insights</div>
                  {''.join([f'<div class="pd-insight"><span style="color:{s["accent"]}">▸</span> {ins}</div>' for ins in project['insights']])}
                </div>
                <div class="proj-impact" style="border-left:3px solid {s['accent']}; background:{s['bg']}">
                  <div class="pd-label">📈 Business Impact</div>
                  <p class="pd-text" style="font-weight:600; color:#1e293b">{project['impact']}</p>
                </div>
                """, unsafe_allow_html=True)

            with c2:
                tool_chips = "".join([
                    f'<span class="proj-tool" style="border-color:{s["accent"]}44; color:{s["accent"]}">{t}</span>'
                    for t in project['tools']
                ])
                st.markdown(f"""
                <div class="proj-detail-block">
                  <div class="pd-label">🛠️ Tools Used</div>
                  <div class="proj-tools-cloud">{tool_chips}</div>
                </div>
                """, unsafe_allow_html=True)

        st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
