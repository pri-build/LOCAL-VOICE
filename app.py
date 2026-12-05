
import streamlit as st
from database import create_table, get_complaints

st.set_page_config(
    page_title="LOCAL VOICE",
    page_icon="📢",
    layout="wide"
)

create_table()

st.markdown("""
<style>
.stApp {
    background-color: #0B1120;
    color: white;
}
h1, h2, h3, p, label {
    color: white !important;
}
.hero {
    background: linear-gradient(135deg, #172554, #312E81);
    padding: 45px;
    border-radius: 18px;
    text-align: center;
    margin-bottom: 25px;
}
.hero h1 {
    font-size: 45px;
}
.hero p {
    font-size: 18px;
    color: #D1D5DB !important;
}
div.stButton > button {
    background-color: #6366F1;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 25px;
}
</style>
""", unsafe_allow_html=True)

st.sidebar.title("📢 LOCAL VOICE")
page = st.sidebar.radio(
    "Navigation",
    ["Home", "Report an Issue", "View Complaints", "Admin Dashboard"]
)

if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>📢 LOCAL VOICE</h1>
        <p>Your Voice. Your Community. Your Change.</p>
        <p>Report local problems and help make your community better.</p>
    </div>
    """, unsafe_allow_html=True)

    complaints = get_complaints()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Complaints", len(complaints))

    with col2:
        pending = sum(1 for c in complaints if c[7] == "Pending")
        st.metric("Pending Issues", pending)

    with col3:
        resolved = sum(1 for c in complaints if c[7] == "Resolved")
        st.metric("Resolved Issues", resolved)

    st.divider()

    st.subheader("🏙️ How LOCAL VOICE Works")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("### 📝 Report")
        st.write("Submit your local community problem.")

    with c2:
        st.markdown("### 📊 Track")
        st.write("Monitor the progress of your complaint.")

    with c3:
        st.markdown("### ✅ Resolve")
        st.write("Help create a cleaner and better community.")

    st.info("Together, we can make our community better!")


elif page == "Report an Issue":
    from pathlib import Path

    st.header("📝 Report a Community Issue")
    st.write("Fill in the details below to submit your complaint.")

    with st.form("complaint_form"):
        name = st.text_input("Your Name")
        
        category = st.selectbox(
            "Issue Category",
            [
                "Road and Potholes",
                "Water Supply",
                "Electricity",
                "Garbage and Sanitation",
                "Street Lights",
                "Drainage",
                "Other"
            ]
        )

        title = st.text_input("Issue Title")
        description = st.text_area("Describe the Issue")
        location = st.text_input("Issue Location")

        uploaded_image = st.file_uploader(
            "Upload an Image (Optional)",
            type=["jpg", "jpeg", "png"]
        )

        submitted = st.form_submit_button("Submit Complaint")

        if submitted:
            if not name or not title or not description or not location:
                st.error("Please fill in all required fields.")
            else:
                image_path = ""

                if uploaded_image is not None:
                    upload_folder = Path("uploads")
                    upload_folder.mkdir(exist_ok=True)

                    image_path = str(
                        upload_folder / uploaded_image.name
                    )

                    with open(image_path, "wb") as file:
                        file.write(uploaded_image.getvalue())

                from database import add_complaint

                add_complaint(
                    name,
                    category,
                    title,
                    description,
                    location,
                    image_path
                )

                st.success("Your complaint has been submitted successfully!")
                st.rerun()


elif page == "View Complaints":
    st.header("📋 Community Complaints")

    complaints = get_complaints()

    if not complaints:
        st.info("No complaints have been submitted yet.")
    else:
        for complaint in complaints:
            with st.container(border=True):
                st.subheader(f"#{complaint[0]} - {complaint[3]}")
                st.write(f"**Category:** {complaint[2]}")
                st.write(f"**Description:** {complaint[4]}")
                st.write(f"**Location:** {complaint[5]}")
                st.write(f"**Status:** {complaint[7]}")
                st.write(f"**Reported on:** {complaint[8]}")

                if complaint[6]:
                    from pathlib import Path

                    if Path(complaint[6]).exists():
                        st.image(complaint[6], width=300)



elif page == "Admin Dashboard":

    st.header("🔐 Admin Login")

    if not st.session_state.get("admin_authenticated", False):

        with st.form("admin_login"):
            password = st.text_input(
                "Enter Admin Password",
                type="password"
            )

            login = st.form_submit_button("Login")

            if login:
                if password == "taecy1530":
                    st.session_state.admin_authenticated = True
                    st.success("Login successful!")
                    st.rerun()
                else:
                    st.error("Incorrect password!")

    else:
        st.header("⚙️ Admin Dashboard")
        st.success("Welcome, Admin!")

        if st.button("Logout"):
            st.session_state.admin_authenticated = False
            st.rerun()

        complaints = get_complaints()

        if not complaints:
            st.info("No complaints available.")
        else:
            for complaint in complaints:
                with st.container(border=True):
                    st.subheader(f"Complaint #{complaint[0]}")

                    st.write(f"**Title:** {complaint[3]}")
                    st.write(f"**Category:** {complaint[2]}")
                    st.write(f"**Location:** {complaint[5]}")
                    st.write(f"**Description:** {complaint[4]}")

                    current_status = complaint[7]

                    new_status = st.selectbox(
                        "Update Status",
                        ["Pending", "In Progress", "Resolved"],
                        index=["Pending", "In Progress", "Resolved"].index(current_status),
                        key=f"status_{complaint[0]}"
                    )

                    if st.button(
                        "Update Status",
                        key=f"update_{complaint[0]}"
                    ):
                        from database import update_status

                        update_status(complaint[0], new_status)
                        st.success("Complaint status updated!")
                        st.rerun()

