import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

student_data = {
    "student_id": range(1, 11),  # Student IDs from 1 to 10
    "hours_studied": [2.5, 9.0, 6.5, 8.0, 4.0, 7.5, 5.0, 9.5, 3.0, 6.0],
    "exam_score": [60, 92, 81, 88, 70, 85, 75, 98, 65, 79],
}

#1. Pandas data frame from the student dictionary
student_df = pd.DataFrame(student_data)

#2. calculate the score per hour
student_df["score_per_hour"] = student_df["exam_score"] / student_df["hours_studied"]

#3. Get a feel of the data
print('Analyzing Data')
print(student_df)

print('----Statistics Summary----')
print(student_df.describe())

#4. Visualizing the data to gain better insights
print('---Visualizing Data---')
sns.set_theme(style='whitegrid')

plt.figure(figsize=(10, 6))
barplot = sns.scatterplot(
  x='hours_studied',
  y='exam_score',
  data=student_df,
  hue='hours_studied',
  palette='viridis',
  legend=False,
)

# Create title and labels for the data
plt.title('Study Efficiency', fontsize=16)
plt.xlabel('Study Hours', fontsize=12)
plt.ylabel('Exam Scores', fontsize=12)

#Display the chart
plt.show()