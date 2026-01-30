import numpy as np

#Step 1: Generate random student marks
marks = np.random.randint(0, 101, size=30)
print(marks)

#Step 2: Calculate average, max, min

average = np.mean(marks)
max_score = np.max(marks)
min_score = np.min(marks)
print(f"Average: {average}, Max: {max_score}, Min: {min_score}")

#Step 3: Find top 5 scores  
top_5 = np.sort(marks)[-5:]
print(f"Top 5 scores: {top_5}")

#Step 4: Count students scoring above 50
count_above_50 = np.sum(marks > 50)
print(f"Students scoring above 50: {count_above_50}")

#Step 5: Reshape marks into a 2D array (6 students, 5 subjects)
reshaped = marks.reshape(6, 5)  # 6 rows, 5 columns
print(reshaped)

#Step 6: Calculate average marks for each student (row-wise)
row_avg = np.mean(reshaped, axis=1)
print(f"Row averages: {row_avg}")
