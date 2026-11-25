import matplotlib.pyplot as plt

# 1. Line Plot: Weekly Temperature
days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
temps = [24, 26, 25, 28, 30, 29, 27]
plt.plot(days, temps, marker='o', color='blue')
plt.xlabel('Day')
plt.ylabel('Temperature(C)')
plt.title('weekly temperature')
plt.show()

# 2. Bar Chart: Scores by Department
depts = ['CS', 'ECE', 'MECH', 'CIVIL']
Scores = [86, 79, 74, 81]
plt.bar(depts, Scores, color='teal')
plt.xlabel('Department')
plt.ylabel('Average score')
plt.title('scores by Department')
plt.show()

# 3. Scatter Plot: Hours vs Scores
hours = [1, 2, 2, 3, 4, 4, 5, 6, 7, 8]
scores = [40, 45, 50, 55, 58, 63, 68, 74, 82, 90]
plt.scatter(hours, scores, color='navy')
plt.xlabel('study hours')
plt.ylabel('score')
plt.title('Hours vs Scores')
plt.show()

# 4. Histogram: Score Distribution
scores = [55, 61, 63, 68, 70, 72, 75, 78, 81, 85, 88, 91, 95]
plt.hist(scores, bins=5, color='orange', edgecolor='black')
plt.xlabel('score range')
plt.ylabel('Number of students')
plt.title('Score Distribution')
plt.show()

# 5. Subplots: Combining all 4 charts
days, temp = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'], [24, 26, 25, 28, 30, 29, 27]
depts, scores = ['CS', 'ECE', 'MECH', 'CIVIL'], [86, 79, 74, 81]
hours, marks =, [40, 45, 50, 55, 58, 63, 68, 74, 82, 90]
exam_scores = [55, 61, 63, 68, 70, 72, 75, 78, 81, 85, 88, 91, 95]

plt.subplot(2, 2, 1)
plt.plot(days, temps, marker='o')
plt.title('line')

plt.subplot(2, 2, 2)
plt.bar(depts, scores, color='teal')
plt.title('Bar')

plt.subplot(2, 2, 3)
plt.scatter(hours, marks)
plt.title('Scatter')

plt.subplot(2, 2, 4)
plt.hist(exam_scores)
plt.title('Histogram')

plt.tight_layout()
plt.show()

# 6. Styled Line Plot
days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
temps = [24, 26, 25, 28, 30, 29, 27]
plt.plot(days, temps, marker='o', color='blue', linestyle='--', markersize=9)
plt.xlabel('Day')
plt.ylabel('Temperature(C)')
plt.title('weekly temperature')
plt.show()

# 7. Bar Chart with Transparency (alpha)
depts = ['CS', 'ECE', 'MECH', 'CIVIL']
Scores = [86, 79, 74, 81]
plt.bar(depts, Scores, color='teal', alpha=0.5)
plt.xlabel('Department')
plt.ylabel('Average score')
plt.title('scores by Department')
plt.show()

# 8. Pie Chart: Temperature
days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
temps = [24, 26, 25, 28, 30, 29, 27]
plt.figure(figsize=(6, 6))
plt.pie(temps, labels=days, shadow=True)
plt.title("temperature")
plt.show()

# 9. Pie Chart: Scores
hours = [1, 2, 2, 3, 4, 4, 5, 6, 7, 8]
scores = [40, 45, 50, 55, 58, 63, 68, 74, 82, 90]
plt.figure(figsize=(6, 6))
plt.pie(hours, labels=scores, shadow=True)
plt.title("scores")
plt.show()
