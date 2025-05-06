import streamlit as st

def get_classification(cwa):
    if cwa >= 70:
        return "🎓 First Class"
    elif cwa >= 60:
        return "🥈 Second Class Upper"
    elif cwa >= 50:
        return "🥉 Second Class Lower"
    elif cwa >= 40:
        return "🎖️ Third Class"
    else:
        return "💀 Fail / No Class"

def get_grade(cwa):
    if cwa >= 70:
        return "A"
    elif cwa >= 60:
        return "B"
    elif cwa >= 50:
        return "C"
    elif cwa >= 40:
        return "D"
    else:
        return "F"

st.title("📊 CRYPTIC's CWA CALC - Cumulative Weighted Average Calculator")

num_subjects = st.number_input("Enter the number of subjects", min_value=1, step=1)

if num_subjects:
    total_weighted_score = 0
    total_credit_hours = 0

    st.subheader("📘 Enter Subject Info")

    for i in range(num_subjects):
        st.markdown(f"### Subject {i + 1}")
        subject_name = st.text_input(f"Subject name {i + 1}", key=f"name_{i}")
        mark = st.number_input(f"Mark for {subject_name}", min_value=0.0, max_value=100.0, key=f"mark_{i}")
        credit = st.number_input(f"Credit hours for {subject_name}", min_value=1.0, key=f"credit_{i}")

        total_weighted_score += mark * credit
        total_credit_hours += credit

    if total_credit_hours > 0:
        cwa = total_weighted_score / total_credit_hours
        grade = get_grade(cwa)
        classification = get_classification(cwa)

        st.success(f"✅ Your CWA is: {round(cwa, 2)}")
        st.info(f"🅰️ Grade: {grade}")
        st.warning(f"🏅 Classification: {classification}")
    else:
        st.error("Total credit hours must be greater than zero.")
