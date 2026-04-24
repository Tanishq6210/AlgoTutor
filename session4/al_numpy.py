import numpy as np

# ===============================
# STEP 1: Create sample marks data
# ===============================

marks = np.array([
    [80, 85, 78, 90, 88],
    [92, 95, 91, 89, 94],
    [65, 70, 60, 75, 68],
    [88, 82, 84, 86, 90]
])

print("Marks Dataset:\n", marks)


# ===============================
# STEP 2: Shape and Dimension
# ===============================

print("Shape:", marks.shape)
print("Dimension:", marks.ndim)
print("Total elements:", marks.size)


# ===============================
# STEP 3: Row-wise Total Marks
# ===============================

total_marks = marks.sum(axis=1)

print("Total Marks:", total_marks)


# ===============================
# STEP 4: Percentage Calculation
# ===============================

percentage = total_marks / 5

print("Percentage:", percentage)


# ===============================
# STEP 5: Broadcasting Example
# ===============================

bonus_marks = marks + 5

print("Marks after bonus:\n", bonus_marks)


# ===============================
# STEP 6: Mean Subject Marks
# ===============================

subject_avg = marks.mean(axis=0)

print("Subject-wise Average:", subject_avg)


# ===============================
# STEP 7: Conditional Grade Assignment
# ===============================

grades = np.where(
    percentage >= 90, "A",
    np.where(percentage >= 75, "B",
             np.where(percentage >= 60, "C", "D"))
)

print("Grades:", grades)


# ===============================
# STEP 8: Reshape Example
# ===============================

flat = marks.reshape(20)

print("Flattened array:", flat)


# ===============================
# STEP 9: Indexing Example
# ===============================

print("First student marks:", marks[0])
print("All students subject1:", marks[:, 0])