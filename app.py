import streamlit as st
import requests

# Page config
st.set_page_config(
    page_title="Account Plan Generator",
    page_icon="🎯",
    layout="centered"
)

# Simple password protection
def check_password():
    """Returns True if the user has entered the correct password."""
    
    def password_entered():
        if st.session_state["password"] == st.secrets.get("password", "sailpoint2024"):
            st.session_state["password_correct"] = True
            del st.session_state["password"]
        else:
            st.session_state["password_correct"] = False

    if "password_correct" not in st.session_state:
        st.text_input(
            "Password", 
            type="password", 
            on_change=password_entered, 
            key="password",
            placeholder="Enter password to access"
        )
        return False
    
    elif not st.session_state["password_correct"]:
        st.text_input(
            "Password", 
            type="password", 
            on_change=password_entered, 
            key="password",
            placeholder="Enter password to access"
        )
        st.error("😕 Incorrect password")
        return False
    
    return True


if check_password():
    
    # Header
    st.title("🎯 Account Plan Generator")
    st.markdown("Enter account details below to generate your account plan via n8n.")
    st.divider()
    
    # Webhook URL configuration
    # You can move this to secrets.toml for production
    WEBHOOK_URL = st.secrets.get(
        "webhook_url", 
        "https://jonny1521.app.n8n.cloud/webhook/account-plan-generator"
    )
    
    # Form
    with st.form("account_plan_form"):
        
        # Company Name
        company_name = st.text_input(
            "Company Name",
            placeholder="e.g., Acme Corporation",
            help="The official name of the target account"
        )
        
        # Company URL
        company_url = st.text_input(
            "Company Website URL",
            placeholder="e.g., https://acmecorp.com",
            help="Main corporate website for research"
        )
        
        # Sector type for fiscal year logic
        sector_type = st.selectbox(
            "Sector Type",
            options=["Private Sector", "Public Sector (Canada)"],
            help="Public sector accounts typically have different fiscal years"
        )
        
        # Tech Stack
        tech_stack = st.text_area(
            "Tech Stack",
            placeholder="Paste tech stack from TechTarget or ZoomInfo here...\n\ne.g., Workday, Salesforce, AWS, Okta, ServiceNow, CrowdStrike, SAP, Microsoft 365...",
            height=200,
            help="Raw tech stack data - the AI will categorize it automatically"
        )
        
        # Previous engagement info (optional)
        previous_engagement = st.text_area(
            "Previous Engagement (Optional)",
            placeholder="Any previous discovery calls, opportunities, or intel about this account...",
            height=100,
            help="Leave blank if no previous engagement"
        )
        
        st.divider()
        
        # Submit button
        submitted = st.form_submit_button("🚀 Generate Account Plan", use_container_width=True)
        
        if submitted:
            # Validation
            if not company_name:
                st.error("Please enter a company name.")
            elif not company_url:
                st.error("Please enter a company URL.")
            elif not tech_stack:
                st.error("Please paste the tech stack data.")
            else:
                # Prepare payload
                payload = {
                    "company_name": company_name.strip(),
                    "company_url": company_url.strip(),
                    "sector_type": sector_type,
                    "tech_stack": tech_stack.strip(),
                    "previous_engagement": previous_engagement.strip() if previous_engagement else "No previous discovery or opportunity"
                }
                
                # Send to n8n webhook
                with st.spinner("Sending to n8n workflow..."):
                    try:
                        response = requests.post(
                            WEBHOOK_URL,
                            json=payload,
                            timeout=30
                        )
                        
                        if response.status_code == 200:
                            st.success("✅ Account plan request submitted successfully!")
                            st.balloons()
                            
                            # Show what was sent
                            with st.expander("View submitted data"):
                                st.json(payload)
                                
                        else:
                            st.error(f"Error: Received status code {response.status_code}")
                            st.code(response.text)
                            
                    except requests.exceptions.Timeout:
                        st.warning("⏳ Request sent but timed out waiting for response. The workflow may still be processing.")
                    except requests.exceptions.RequestException as e:
                        st.error(f"Connection error: {str(e)}")

    # Footer
    st.divider()
    st.caption("Built for SailPoint account planning workflows • Powered by n8n")
