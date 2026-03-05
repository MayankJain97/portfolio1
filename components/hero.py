import streamlit as st
import base64


def get_image_base64(image_path):
    try:
        with open(image_path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except:
        return None


def render_hero(data):
    personal = data["personal"]
    img_b64 = get_image_base64("assets/profile.jpg")

    img_html = ""
    if img_b64:
        img_html = f'<img src="data:image/jpeg;base64,{img_b64}" class="profile-img" alt="Mayank Jain"/>'
    else:
        img_html = '<div class="profile-placeholder">MJ</div>'

    st.markdown(f"""
    <section class="hero-section">
        <div class="hero-bg-shape"></div>
        <div class="hero-bg-dots"></div>
        <div class="hero-inner">
            <div class="hero-text-col">
                <div class="hero-eyebrow">
                    <span class="eyebrow-dot"></span>
                    Available for new opportunities
                </div>
                <h1 class="hero-name">Mayank<br/><span class="hero-name-accent">Jain</span></h1>
                <div class="hero-title-pill">{personal['title']}</div>
                <p class="hero-tagline">{personal['tagline']}</p>
                <div class="hero-chips">
                    <span class="chip chip-blue">📊 Business Analysis</span>
                    <span class="chip chip-indigo">⚙️ Change Management</span>
                    <span class="chip chip-amber">☁️ IBM · 6 Years</span>
                    <span class="chip chip-emerald">🎯 PSPO I Certified</span>
                </div>
                <div class="hero-actions">
                    <a href="mailto:{personal['email']}" class="btn-primary-cta">✉️ Get In Touch</a>
                    <a href="{personal['linkedin']}" target="_blank" class="btn-outline-cta">💼 LinkedIn</a>
                </div>
            </div>
            <div class="hero-photo-col">
                <div class="hero-photo-frame">
                    <div class="photo-ring-outer"></div>
                    <div class="photo-ring-inner"></div>
                    {img_html}
                    <div class="photo-badge photo-badge-1">
                        <span class="pb-icon">🏢</span>
                        <span class="pb-text">IBM Alumni</span>
                    </div>
                    <div class="photo-badge photo-badge-2">
                        <span class="pb-icon">🏆</span>
                        <span class="pb-text">IIM Finalist</span>
                    </div>
                </div>
            </div>
        </div>
        <div class="hero-stats-row">
            <div class="hstat">
                <div class="hstat-num">6+</div>
                <div class="hstat-sep"></div>
                <div class="hstat-label">Years at IBM</div>
            </div>
            <div class="hstat-divider"></div>
            <div class="hstat">
                <div class="hstat-num">800+</div>
                <div class="hstat-sep"></div>
                <div class="hstat-label">Users Supported</div>
            </div>
            <div class="hstat-divider"></div>
            <div class="hstat">
                <div class="hstat-num">33%</div>
                <div class="hstat-sep"></div>
                <div class="hstat-label">Efficiency Gained</div>
            </div>
            <div class="hstat-divider"></div>
            <div class="hstat">
                <div class="hstat-num">98%</div>
                <div class="hstat-sep"></div>
                <div class="hstat-label">System Uptime</div>
            </div>
            <div class="hstat-divider"></div>
            <div class="hstat">
                <div class="hstat-num">Top 9</div>
                <div class="hstat-sep"></div>
                <div class="hstat-label">of 953 (IIM)</div>
            </div>
        </div>
    </section>
    """, unsafe_allow_html=True)
