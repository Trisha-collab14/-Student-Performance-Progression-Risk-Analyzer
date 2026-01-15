# -Student-Performance-Progression-Risk-Analyzer
Early identification of at-risk students , Visual academic progress reports and Evidence-based intervention planning
import pandas as pd

import matplotlib.pyplot as plt

df=pd.read_csv(r"c:\Users\prash\AppData\Roaming\Microsoft\Windows\Network Shortcuts\studentperformance.csv")
pc1 = df['math score'].sum()
pc2 = df['reading score'].sum()
pc3 = df['writing score'].sum()

total = pc1 + pc2 + pc3
percentage = [(pc1/total)*100, (pc2/total)*100, (pc3/total)*100]
labels = ['Math Score', 'Reading Score', 'Writing Score']
plt.figure()
plt.pie(percentage, labels=labels, autopct='%1.1f%%', startangle=140)
plt.title('Percentage Distribution of Scores')
plt.show()





import pandas as pd 
df=pd.read_csv(r"c:\Users\prash\AppData\Roaming\Microsoft\Windows\Network Shortcuts\studentperformance.csv")
print(df)





import pandas as pd

# Load the CSV file

df=pd.read_csv(r"c:\Users\prash\AppData\Roaming\Microsoft\Windows\Network Shortcuts\studentperformance.csv")
# Filter: Female students from Group B
group_b_female = df[
    (df["gender"] == "female") &
    (df["race/ethnicity"] == "group B")
]

# Display first few rows
print(group_b_female.head())

# Calculate basic statistics subject-wise
subject_analysis = group_b_female[[
    "math score"]]

print(subject_analysis) 
import matplotlib.pyplot as plt

plt.figure(figsize=(8,5))
plt.hist(subject_analysis["math score"], bins=10, color="skyblue", edgecolor="black")

plt.title("Math Score Distribution - Group B Female Students")
plt.xlabel("Math Score")
plt.ylabel("Number of Students")

plt.show()



import pandas as pd
import numpy as np

# Load dataset

df=pd.read_csv(r"c:\Users\prash\AppData\Roaming\Microsoft\Windows\Network Shortcuts\studentperformance.csv")
# Filter Group B Female students
group_b_female = df[
    (df["gender"] == "female") &
    (df["race/ethnicity"] == "group B")
]

# Calculate Standard Deviation of Math Score
std_dev = group_b_female["math score"].std()

print(f"Consistency Score (Standard Deviation): {std_dev:.2f}")
if std_dev < 10:
    print("High Consistency in Math Scores")
elif std_dev < 15:
    print("Moderate Consistency in Math Scores")
else:
    print("Low Consistency in Math Scores")


import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv(r"c:\Users\prash\AppData\Roaming\Microsoft\Windows\Network Shortcuts\studentperformance.csv")

# Filter Group B Male students
group_b_male = df[
    (df["gender"] == "male") &
    (df["race/ethnicity"] == "group B")
]

# Calculate average scores for each subject
subject_means = group_b_male[[
    "math score",
    "reading score",
    "writing score"
]].mean()

print("Average Scores (Group B Male):")
print(subject_means)

# Find lowest scoring subject
lowest_subject = subject_means.idxmin()
lowest_score = subject_means.min()

print(f"\nLowest Scoring Subject: {lowest_subject}")
print(f"Average Score: {lowest_score:.2f}")


import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(r"c:\Users\prash\AppData\Roaming\Microsoft\Windows\Network Shortcuts\studentperformance.csv")

# Filter Group B Male students
group_b_male = df[
    (df["gender"] == "male") &
    (df["race/ethnicity"] == "group B")
]

# Calculate mean scores
subject_means = group_b_male[[
    "math score",
    "reading score",
    "writing score"
]].mean()

# Plot bar graph
plt.figure(figsize=(8,5))
subject_means.plot(kind="bar", color=["skyblue", "lightgreen", "salmon"])

plt.title("Average Scores of Three Subjects - Group B Male")
plt.ylabel("Average Score")
plt.xlabel("Subject")
plt.xticks(rotation=0)

plt.show()
