
import numpy as np


num_students = 200
data = np.zeros((num_students, 6))
data[:, 0] = np.arange(1001, 1001 + num_students) # id
data[:, 1] = np.random.randint(18, 26, num_students) # Age
data[:, 2] = np.random.uniform(40, 100, num_students) # Attendance
data[:, 3] = np.random.uniform(0, 40, num_students) # Study Hours
data[:, 4] = np.random.uniform(0, 100, num_students) # Midterm
data[:, 5] = data[:, 4] * 0.6 + np.random.normal(10, 5, num_students) # Final 60 percent mid + rest for final 10 avg and 5 variatiion

# Save to CSV
header = "StudentID,Age,Attendance,StudyHours,Midterm,Final"
np.savetxt("student_data.csv", data, delimiter=",", header=header, comments='')


loaded_data = np.genfromtxt("student_data.csv", delimiter=",", skip_header=1)
midterms = loaded_data[:, 4]
finals = loaded_data[:, 5]

mean_final = np.mean(finals)
std_final = np.std(finals)
mean_mid = np.mean(midterms)
std_mid = np.std(midterms)

corr_matrix = np.corrcoef(loaded_data, rowvar=False)
correlation = corr_matrix[4, 5]


predictions = mean_final + correlation * (std_final / std_mid) * (midterms - mean_mid)
mae = np.mean(np.abs(finals - predictions))


with open("analysis_report.txt", "w") as f:
    f.write("STUDENT DATA ANALYSIS REPORT\n")
    f.write(f"Total Students: {num_students}\n")
    f.write(f"Average Final Score: {mean_final:.2f}\n")
    f.write(f"Correlation (Midterm vs Final): {correlation:.2f}\n")
    f.write(f"Predictor Mean Absolute Error: {mae:.2f}\n")

print("Analysis complete. Files 'student_data.csv' and 'analysis_report.txt' generated.")