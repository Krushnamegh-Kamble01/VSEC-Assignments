import matplotlib.pyplot as plt

# ---------- 1. Line + bar side by side ----------
plt.subplot(1, 2, 1); plt.plot([1, 2, 3], [1, 4, 9])
plt.subplot(1, 2, 2); plt.bar(['A', 'B'], [5, 8])
plt.show()
# Output: line curve on the left (x 1-3, y 1-9), bars A=5 and B=8 on the right

# ---------- 2. 2x2 grid: line, bar, scatter, histogram ----------
cats = ('a', 'b', 'c', 'd', 'e')
days, temp = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'], [24, 26, 25, 28, 30, 29, 27]
val = (10, 20, 30, 40, 50)
data = ([55, 61, 63, 68, 70, 72, 75, 78, 81, 85, 88, 91, 95])
plt.subplot(2, 2, 1); plt.plot(days, temp)
plt.subplot(2, 2, 2); plt.bar(cats, val)
plt.subplot(2, 2, 3); plt.scatter(days, temp)
plt.subplot(2, 2, 4); plt.hist(data)
plt.tight_layout()
plt.show()
# Output: top row line (temperature) and bar (a-e); bottom row scatter and histogram

# ---------- 3. Titles on subplots ----------
cats = ('a', 'b', 'c', 'd', 'e')
val = (10, 20, 30, 40, 50)
x, y = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'], [24, 26, 25, 28, 30, 29, 27]
plt.subplot(2, 2, 1)
plt.plot(x, y)
plt.title('Line')
plt.subplot(2, 2, 2)
plt.bar(cats, val)
plt.title('Bar')
plt.show()
# Output: top row only, "Line" and "Bar" titles (the bottom row is empty/not drawn)

# ---------- 4. plt.subplots (object-oriented) ----------
fig, axs = plt.subplots(2, 2)
x, y = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'], [24, 26, 25, 28, 30, 29, 27]
axs[0, 0].plot(x, y)
axs[0, 0].set_title('Line')
cats = ('a', 'b', 'c', 'd', 'e')
val = (10, 20, 30, 40, 50)
axs[0, 1].bar(cats, val)
axs[0, 1].set_title('Bar')
plt.show()
# Output: "Line" and "Bar" on the top row; the bottom two axes are empty (0-1 scale)

# ---------- 5. Multi-line chart with labels and legend ----------
months = ('Jan', 'Feb', "March", 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sept', 'oct', 'Nov', 'Dec')
productA = (5, 10, 20, 30, 35, 40, 20, 40, 50, 45, 30, 60)
productB = (3, 24, 36, 10, 30, 40, 50, 35, 60, 65, 55, 70)
plt.plot(months, productA,
         label='Product A')
plt.plot(months, productB,
         label='Product B')
plt.xlabel('Month')
plt.ylabel('Units Sold')
plt.title('Monthly Sales')
plt.legend()
plt.show()
# Output: two lines (blue = Product A, orange = Product B), titled "Monthly Sales"

# ---------- 6. Grid on the last subplot ----------
plt.subplot(1, 2, 1); plt.plot([1, 2, 3], [1, 4, 9])
plt.subplot(1, 2, 2); plt.bar(['A', 'B'], [5, 8])
plt.grid(linestyle='--', alpha=0.4)
plt.show()
# Output: same as chart 1, with a dashed grid on the bar chart only

# ---------- 7. Grid styles per subplot ----------
cats = ('a', 'b', 'c', 'd', 'e')
val = (10, 20, 30, 40, 50)
x, y = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'], [24, 26, 25, 28, 30, 29, 27]
plt.grid(axis='y')
plt.subplot(2, 2, 1)
plt.plot(x, y)
plt.title('Line'); plt.grid(True, linestyle='--', alpha=0.4)
plt.subplot(2, 2, 2)
plt.bar(cats, val)
plt.title('Bar')
plt.grid(axis='y')
plt.show()
# Output: "Line" with a dashed grid, "Bar" with horizontal grid lines

# ---------- 8. Shared y-axis ----------
fig, axs = plt.subplots(1, 2, sharey=True)
depts = ['CS', 'ECE', 'MECH', 'CIVIL']
term1 = [86, 79, 74, 81]
term2 = [90, 92, 89, 90]
axs[0].bar(depts, term1); axs[0].set_title('Term 1')
axs[1].bar(depts, term2); axs[1].set_title('Term 2')
plt.show()
# Output (notebook showed): Text(0.5, 1.0, 'Term 2')
# Chart: two bar charts, Term 1 and Term 2, sharing the y-axis (0-90)

# ---------- 9. Dashboard using plt.subplot ----------
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
product_a, product_b = [12, 18, 15, 22, 28, 25], [8, 10, 14, 13, 19, 24]
depts, scores = ['CS', 'ECE', 'Mech', 'Civil'], [86, 79, 74, 81]
plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
plt.plot(months, product_a, label='Product A')
plt.plot(months, product_b, label='Product B')
plt.title('Monthly Sales'); plt.legend(); plt.grid(True, linestyle='--', alpha=0.4)
plt.subplot(1, 2, 2)
plt.bar(depts, scores, color='teal')
plt.title('Average Score by Dept'); plt.grid(axis='y')
plt.suptitle('Q1 Dashboard')
plt.tight_layout()
plt.show()
# Output: "Q1 Dashboard" with a sales line chart (left) and teal score bars (right)

# ---------- 10. Same dashboard using plt.subplots ----------
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
product_a, product_b = [12, 18, 15, 22, 28, 25], [8, 10, 14, 13, 19, 24]
depts, scores = ['CS', 'ECE', 'Mech', 'Civil'], [86, 79, 74, 81]
fig, axs = plt.subplots(1, 2, figsize=(10, 4))
axs[0].plot(months, product_a, label='Product A')
axs[0].plot(months, product_b, label='Product B')
axs[0].set_title('Monthly Sales')
axs[0].legend()
axs[0].grid(True, linestyle='--', alpha=0.4)
axs[1].bar(depts, scores, color='teal')
axs[1].set_title('Average Score by Dept')
axs[1].grid(axis='y')
plt.show()
# Output: same two charts as above, without the "Q1 Dashboard" title
