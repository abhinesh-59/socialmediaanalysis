# Import libraries
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset (create a CSV file named social_media.csv)
data = pd.read_csv("social_media.csv")

# Display first 5 rows
print("First 5 Rows:")
print(data.head())

# Basic information
print("\nDataset Info:")
print(data.info())

# Check missing values
print("\nMissing Values:")
print(data.isnull().sum())

# Fill missing values with 0
data.fillna(0, inplace=True)

# Create Engagement column
data['Engagement'] = data['Likes'] + data['Comments'] + data['Shares']

# Top 5 posts based on engagement
top_posts = data.sort_values(by='Engagement', ascending=False).head()
print("\nTop 5 Posts:")
print(top_posts)

# Average engagement
avg_engagement = data['Engagement'].mean()
print("\nAverage Engagement:", avg_engagement)

# Plot 1: Engagement per Post
plt.figure()
plt.bar(data['PostID'], data['Engagement'])
plt.xlabel("Post ID")
plt.ylabel("Engagement")
plt.title("Engagement per Post")
plt.show()

# Plot 2: Likes, Comments, Shares comparison
plt.figure()
data[['Likes', 'Comments', 'Shares']].plot()
plt.title("Likes vs Comments vs Shares")
plt.show()

# Plot 3: Pie chart of engagement distribution
plt.figure()
total = [data['Likes'].sum(), data['Comments'].sum(), data['Shares'].sum()]
labels = ['Likes', 'Comments', 'Shares']
plt.pie(total, labels=labels, autopct='%1.1f%%')
plt.title("Engagement Distribution")
plt.show()

# Most active user
active_user = data.groupby('UserID')['Engagement'].sum().idxmax()
print("\nMost Active User:", active_user)
