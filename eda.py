import pandas as pd
# pyrefly: ignore [missing-import]
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("understanding dataset")

file_name= 'sales_data.csv'
if not os.path.exists(file_name):
    print(f"error:{file_name} is not found")
    exit()

df=pd.read_csv('sales_data.csv')
print("succesfully loaded")
print(f"shape of the dataset is:{df.shape[0]},columns:{df.shape[1]}")
print(df.head())
print(df.tail())
print(df.describe())

print("Handling missing values")
print(df.isnull().sum())

median_age=df['Age'].median()
df['Age']=df['Age'].fillna(median_age)
print(median_age)
print(df.isnull().sum())

mean_spending=df['Spending'].mean()
df['Spending']=df['Spending'].fillna(mean_spending)
print(mean_spending)

#distribution analysis
plt.figure(figsize=(7,4))
df['Spending'].hist(bins=10,color='skyblue',edgecolor='black')
plt.title('Distribution of pending')
plt.xlabel('Spending amount')
plt.ylabel('number of customers')
plt.show()

#correlation matrix
correlation=df.corr(numeric_only=True)
print(correlation)

print('plotting correlation heatmap')
plt.figure(figsize=(7,4))
sns.heatmap(correlation,annot=True,cmap='coolwarm',fmt=".2f")
plt.title("correlation heatmap")
plt.show()

#outlier detection
plt.figure(figsize=(7,4))
sns.boxplot(x=df['Age'],color='lightgreen')
plt.title('Boxplot of Customer age')
plt.xlabel('age')
plt.show()