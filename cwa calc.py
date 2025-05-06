def calculate_cwa():
    print("📊 CRYPTIC's CWA CALC - Cumulative Weighted Average Calculator")
    num_subjects = int(input("Enter number of subjects: "))

    total_weighted_scores = 0
    total_credit_hours = 0

    for i in range(num_subjects):
        print(f"\nSubject {i + 1}")
        subject = input("Enter subject name: ")
        mark = float(input(f"Enter mark for {subject}: "))
        credit = float(input(f"Enter credit hour for {subject}: "))

        total_weighted_scores += mark * credit
        total_credit_hours += credit

    if total_credit_hours == 0:
        print("❌ Error: Total credit hours cannot be zero.")
        return

    cwa = total_weighted_scores / total_credit_hours

    # Determine grade
    if cwa >= 70:
        grade = "A"
        classification = "🎓 First Class"
    elif cwa >= 60:
        grade = "B"
        classification = "🥈 Second Class Upper"
    elif cwa >= 50:
        grade = "C"
        classification = "🥉 Second Class Lower"
    elif cwa >= 40:
        grade = "D"
        classification = "🎖️ Third Class"
    else:
        grade = "F"
        classification = "💀 Fail / No Class"

    print(f"\n✅ Your CWA is: {round(cwa, 2)}")
    print(f"🎓 Grade: {grade}")
    print(f"🏅 Classification: {classification}")

# Run it directly
if __name__ == "__main__":
    calculate_cwa()



