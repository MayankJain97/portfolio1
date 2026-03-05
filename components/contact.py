import streamlit as st


def render_contact(data):
    personal = data["personal"]

    st.markdown("""
    <div class="section-wrap">
      <div class="section-label">REACH OUT</div>
      <h2 class="section-heading">Get In Touch</h2>
      <p class="section-sub">Let's connect and build something impactful together</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1], gap="large")

    with col1:
        st.markdown(f"""
        <div class="contact-card">
          <h3 class="contact-card-title">Contact Details</h3>
          <div class="contact-row">
            <div class="cr-icon" style="background:#eff6ff">📧</div>
            <div><div class="cr-label">Email</div>
            <a href="mailto:{personal['email']}" class="cr-val">{personal['email']}</a></div>
          </div>
          <div class="contact-row">
            <div class="cr-icon" style="background:#f0fdf4">📱</div>
            <div><div class="cr-label">Phone</div>
            <span class="cr-val">{personal['phone']}</span></div>
          </div>
          <div class="contact-row">
            <div class="cr-icon" style="background:#f5f3ff">💼</div>
            <div><div class="cr-label">LinkedIn</div>
            <a href="{personal['linkedin']}" target="_blank" class="cr-val">linkedin.com/in/mayankjainibm</a></div>
          </div>
          <div class="contact-row">
            <div class="cr-icon" style="background:#fff7ed">📍</div>
            <div><div class="cr-label">Location</div>
            <span class="cr-val">{personal['location']}</span></div>
          </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="contact-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="contact-card-title">Send a Message</h3>', unsafe_allow_html=True)
        with st.form("contact_form", clear_on_submit=True):
            name    = st.text_input("Your Name", placeholder="John Doe")
            email   = st.text_input("Your Email", placeholder="john@example.com")
            subject = st.text_input("Subject", placeholder="Collaboration Opportunity")
            message = st.text_area("Message", placeholder="Hi Mayank, I'd love to connect about...", height=110)
            sent    = st.form_submit_button("🚀 Send Message", use_container_width=True)
            if sent:
                if name and email and message:
                    st.success(f"✅ Thanks {name}! Message noted. Mayank will respond shortly.")
                else:
                    st.error("Please fill in all required fields.")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("""
    <div class="footer">
        <div class="footer-name">Mayank Jain</div>
        <div class="footer-sub">Business Analyst · Change Management · IBM Alumni</div>
        <div class="footer-copy">© 2025 · Built with ❤️ using Streamlit</div>
    </div>
    """, unsafe_allow_html=True)
