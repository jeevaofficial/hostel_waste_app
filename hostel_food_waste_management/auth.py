import os
import streamlit as st

def render_auth_screen():
    st.markdown("""<style>[data-testid=\"stSidebar\"] { display: none; }</style>""", unsafe_allow_html=True)
    st.markdown('<div class="auth-shell">', unsafe_allow_html=True)
    left, right = st.columns([1.1, 1])

    with left:
        st.markdown('<div class="auth-card">', unsafe_allow_html=True)
        st.markdown('<div class="auth-pill">welcome</div>', unsafe_allow_html=True)
        st.markdown('<div class="auth-title">Hostel Waste Manager</div>', unsafe_allow_html=True)
        st.markdown('<div class="auth-subtitle">Log in or create an account to unlock smart insights, meal tracking, and AI suggestions.</div>', unsafe_allow_html=True)

        tab_login, tab_register = st.tabs(["Login", "Create Account"])

        with tab_login:
            with st.form("login_form"):
                username = st.text_input("Username", placeholder="Enter your name")
                password = st.text_input("Password", type="password", placeholder="Enter your password")
                submit_login = st.form_submit_button("Login")
                if submit_login:
                    if username and password:
                        st.session_state.authenticated = True
                        st.session_state.auth_user = username
                        st.success("Welcome back! Redirecting...")
                        st.rerun()
                    else:
                        st.error("Please enter both username and password.")

        with tab_register:
            with st.form("register_form"):
                full_name = st.text_input("Full Name", placeholder="Your full name")
                email = st.text_input("Email", placeholder="name@example.com")
                new_password = st.text_input("Create Password", type="password", placeholder="Create a password")
                confirm_password = st.text_input("Confirm Password", type="password", placeholder="Re-enter password")
                submit_register = st.form_submit_button("Create Account")
                if submit_register:
                    if not (full_name and email and new_password and confirm_password):
                        st.error("Please complete all fields.")
                    elif new_password != confirm_password:
                        st.error("Passwords do not match.")
                    else:
                        st.session_state.authenticated = True
                        st.session_state.auth_user = full_name
                        st.success("Account created! Redirecting...")
                        st.rerun()

        st.markdown('</div>', unsafe_allow_html=True)

    with right:
        st.markdown('<div class="auth-visual">', unsafe_allow_html=True)
        st.markdown("### Why this matters")
        st.write("See waste patterns, reduce costs, and make smarter meal planning decisions every day.")
        st.markdown('<div class="auth-stat">Meals Tracked <span>12,540+</span></div>', unsafe_allow_html=True)
        st.markdown('<div class="auth-stat">Estimated Savings <span>₹3.2L</span></div>', unsafe_allow_html=True)
        st.markdown('<div class="auth-stat">CO₂ Impact <span>4.8t</span></div>', unsafe_allow_html=True)
        st.markdown("#### Your next steps")
        st.write("Log daily data, review insights, and share feedback with the kitchen team.")
        st.markdown('</div>', unsafe_allow_html=True)

