import streamlit as st

ICONS = {
    "Business Analysis": "🔍",
    "Data Analytics": "📊",
    "Tools & Platforms": "🛠️",
    "Management & Agile": "🚀"
}

PALETTE = {
    "Business Analysis":  {"bar": "#1a56db", "bg": "#eff6ff", "border": "#bfdbfe"},
    "Data Analytics":     {"bar": "#0e9f6e", "bg": "#f0fdf4", "border": "#bbf7d0"},
    "Tools & Platforms":  {"bar": "#d97706", "bg": "#fffbeb", "border": "#fde68a"},
    "Management & Agile": {"bar": "#7c3aed", "bg": "#f5f3ff", "border": "#ddd6fe"},
}


def render_skills(data):
    skills = data["skills"]
    tools  = data.get("tools", [])

    st.markdown("""
    <div class="section-wrap">
      <div class="section-label">EXPERTISE</div>
      <h2 class="section-heading">Skills & Capabilities</h2>
      <p class="section-sub">A snapshot of my technical and functional strengths</p>
    </div>
    """, unsafe_allow_html=True)

    cols = st.columns(2)
    for idx, (category, skill_list) in enumerate(skills.items()):
        p = PALETTE.get(category, {"bar": "#1a56db", "bg": "#eff6ff", "border": "#bfdbfe"})
        icon = ICONS.get(category, "🔧")
        with cols[idx % 2]:
            bars_html = ""
            for s in skill_list:
                bars_html += f"""
                <div class="sk-item">
                  <div class="sk-row">
                    <span class="sk-name">{s['name']}</span>
                    <span class="sk-pct" style="color:{p['bar']}">{s['level']}%</span>
                  </div>
                  <div class="sk-track">
                    <div class="sk-fill" style="width:{s['level']}%; background:{p['bar']};"></div>
                  </div>
                </div>"""

            st.markdown(f"""
            <div class="skill-card" style="background:{p['bg']}; border:1.5px solid {p['border']};">
              <div class="skill-card-header">
                <span class="skill-card-icon">{icon}</span>
                <span class="skill-card-title" style="color:{p['bar']}">{category}</span>
              </div>
              {bars_html}
            </div>
            """, unsafe_allow_html=True)

    # Tools cloud
    tags = "".join([f'<span class="tool-chip">{t}</span>' for t in tools])
    st.markdown(f"""
    <div class="tools-wrap">
      <div class="tools-title">🧰 Tools & Technologies</div>
      <div class="tools-cloud">{tags}</div>
    </div>
    """, unsafe_allow_html=True)
