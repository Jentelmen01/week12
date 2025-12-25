def process_exam_scores(filename):
    subject_totals = {}
    failing_students = []
    with open(filename, "r") as file:
        for line in file:
            parts = line.strip().split(",")
            if len(parts) != 4:
                continue
            student_name = parts[0]
            subject = parts[1]
            try:
                part1 = int(parts[2])
                part2 = int(parts[3])
            except ValueError:
                continue
            total_score = part1 + part2
            if subject not in subject_totals:
                subject_totals[subject] = 0
            subject_totals[subject] += total_score
            if total_score < 100:
                failing_students.append((student_name, total_score))
    return subject_totals, failing_students


def save_grade_report(subject_totals, failing_students):
    with open("grade_report.txt", "w") as file:
        file.write("SUBJECT TOTAL POINTS\n")
        file.write("--------------------\n")
        for subject, total in subject_totals.items():
            file.write(f"{subject}: {total}\n")

        file.write("\nAT RISK STUDENTS (< 100 pts)\n")
        file.write("----------------------------\n")
        for name, score in failing_students:
            file.write(f"{name} ({score} pts)\n")
subject_totals, failing_students = process_exam_scores("exam_scores.txt")
save_grade_report(subject_totals, failing_students)