import streamlit as st

# Page Config
st.set_page_config(page_title="JK World", page_icon="🌍", layout="centered")

# Add CSS for Gradient Background on Main Container
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #ff7e5f, #feb47b, #86a8e7, #91eae4);
        background-size: 400% 400%;
        animation: gradient 15s ease infinite;
    }
    @keyframes gradient {
        0% {background-position: 0% 50%;}
        50% {background-position: 100% 50%;}
        100% {background-position: 0% 50%;}
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Title and Header
st.title("🌍 Welcome to JK World")
st.header("✅Enter Your Details")

# Inputs
name = st.text_input("Enter Your Name:")
fname = st.text_input("Enter Your Father's Name:")
adr = st.text_area("Enter Your Address:")
student_class = st.selectbox("Select Your Class:", 
                             ["Select Class", 1,2,3,4,5,6,7,8,9,10,11,12,"B.Tech","M.Tech","B.Com"])

# Button Action
if st.button("✅ Done"):
    if name.strip() == "" or fname.strip() == "" or adr.strip() == "" or student_class == "Select Class":
        st.error("⚠ Please fill all the details before submitting.")
    else:
        st.subheader("✅ Your Details:")
        st.markdown(f"""
        **Name:** {name}  
        **Father's Name:** {fname}  
        **Address:** {adr}  
        **Class:** {student_class}
        """)
        st.success("Thank you for visiting!")
