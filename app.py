
import streamlit as st
from pathlib import Path
from database import create_table, get_complaints, update_remarks

st.set_page_config(
    page_title="LOCAL VOICE",
    page_icon="📢",
    layout="wide"
)

create_table()

# Change this to a new password.
# Do not push a real password to a public GitHub repository.
ADMIN_PASSWORD = "taecy1530"

css_file = Path(__file__).parent / "assets" / "style.css"

with open(css_file, encoding="utf-8") as file:
    st.markdown(
        f"<style>{file.read()}</style>",
        unsafe_allow_html=True
    )


# SIDEBAR NAVIGATION

st.sidebar.title("📢 LOCAL VOICE")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Report an Issue",
        "View Complaints",
        "Track Complaint",
        "Analytics Dashboard",
        "Admin Dashboard"
    ]
)


# HOME PAGE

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


# REPORT AN ISSUE PAGE

elif page == "Report an Issue":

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


# VIEW COMPLAINTS PAGE WITH SEARCH AND FILTER

elif page == "View Complaints":

    st.header("📋 Community Complaints")

    complaints = get_complaints()

    if not complaints:
        st.info("No complaints have been submitted yet.")

    else:

        st.subheader("🔍 Search & Filter")

        search = st.text_input(
            "Search complaints",
            placeholder="Search by title, description or location..."
        )

        categories = sorted(set(c[2] for c in complaints))

        category_options = ["All Categories"] + categories

        selected_category = st.selectbox(
            "Filter by Category",
            category_options
        )

        status_options = [
            "All Status",
            "Pending",
            "In Progress",
            "Resolved"
        ]

        selected_status = st.selectbox(
            "Filter by Status",
            status_options
        )

        filtered_complaints = []

        for complaint in complaints:

            search_text = (
                str(complaint[3]) + " " +
                str(complaint[4]) + " " +
                str(complaint[5])
            ).lower()

            if search.lower() in search_text:

                if selected_category == "All Categories" or complaint[2] == selected_category:

                    if selected_status == "All Status" or complaint[7] == selected_status:

                        filtered_complaints.append(complaint)

        st.write(
            f"**Showing {len(filtered_complaints)} complaints**"
        )

        if not filtered_complaints:

            st.warning("No matching complaints found.")

        else:

            for complaint in filtered_complaints:

                with st.container(border=True):

                    st.subheader(
                        f"#{complaint[0]} - {complaint[3]}"
                    )

                    st.write(f"**Category:** {complaint[2]}")
                    st.write(f"**Description:** {complaint[4]}")
                    st.write(f"**Location:** {complaint[5]}")
                    st.write(f"**Status:** {complaint[7]}")
                    st.write(f"**Reported on:** {complaint[8]}")

                    if complaint[6] and Path(complaint[6]).exists():
                        st.image(complaint[6], width=300)


# TRACK COMPLAINT PAGE

elif page == "Track Complaint":

    st.header("🔎 Track Your Complaint")

    st.write(
        "Enter your Complaint ID to check its current status."
    )

    complaint_id = st.number_input(
        "Enter Complaint ID",
        min_value=1,
        step=1
    )

    if st.button("Track Complaint"):

        complaints = get_complaints()

        matched_complaint = None

        for complaint in complaints:

            if complaint[0] == complaint_id:
                matched_complaint = complaint
                break

        if matched_complaint:

            st.success("Complaint found!")

            st.subheader(
                f"Complaint #{matched_complaint[0]}"
            )

            st.write(f"**Title:** {matched_complaint[3]}")
            st.write(f"**Category:** {matched_complaint[2]}")
            st.write(f"**Location:** {matched_complaint[5]}")
            st.write(f"**Status:** {matched_complaint[7]}")
            st.write(f"**Reported on:** {matched_complaint[8]}")

        else:

            st.error("No complaint found with this ID.")

# ANALYTICS DASHBOARD

elif page == "Analytics Dashboard":

    st.header("📊 Analytics Dashboard")

    complaints = get_complaints()

    if not complaints:
        st.info("No complaints available for analytics.")

    else:
        import pandas as pd

        df = pd.DataFrame(
            complaints,
            columns=[
                "ID", "Name", "Category", "Title",
                "Description", "Location", "Image",
                "Status", "Created At", "Admin Remarks"
            ]
        )

        st.subheader("📌 Complaint Overview")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Total Complaints", len(df))

        with col2:
            st.metric("Pending", (df["Status"] == "Pending").sum())

        with col3:
            st.metric("In Progress", (df["Status"] == "In Progress").sum())

        with col4:
            st.metric("Resolved", (df["Status"] == "Resolved").sum())

        st.divider()

        status_counts = df["Status"].value_counts()
        st.bar_chart(status_counts, horizontal=True)

        st.subheader("📂 Complaints by Category")
        st.bar_chart(df["Category"].value_counts())

# ADMIN DASHBOARD PAGE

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

                if password == ADMIN_PASSWORD:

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

                    st.subheader(
                        f"Complaint #{complaint[0]}"
                    )

                    st.write(f"**Title:** {complaint[3]}")
                    st.write(f"**Category:** {complaint[2]}")
                    st.write(f"**Location:** {complaint[5]}")
                    st.write(f"**Description:** {complaint[4]}")
                    st.write("**Admin Remarks:**")

                    remarks = st.text_area(
                        "Add your remarks",
                        value=complaint[9] if complaint[9] else "",
                        key=f"remarks_{complaint[0]}"
                    )

                    if st.button("Save Remarks", key=f"save_remarks_{complaint[0]}"):

                        update_remarks(complaint[0], remarks)

                        st.success("Admin remarks saved successfully!")
                        st.rerun()

                    current_status = complaint[7]

                    status_list = [
                        "Pending",
                        "In Progress",
                        "Resolved"
                    ]

                    new_status = st.selectbox(
                        "Update Status",
                        status_list,
                        index=status_list.index(current_status),
                        key=f"status_{complaint[0]}"
                    )

                    if st.button(
                        "Update Status",
                        key=f"update_{complaint[0]}"
                    ):

                        from database import update_status

                        update_status(
                            complaint[0],
                            new_status
                        )

                        st.success("Complaint status updated!")
                        st.rerun()
