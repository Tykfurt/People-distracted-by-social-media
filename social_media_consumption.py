#Read the file
import pandas as pd
df = pd.read_csv('smmh.csv')

#define variables: Result, and the highest number for result
result = df.groupby('Age')['9. How often do you find yourself using Social media without a specific purpose?'].mean()
highest = result.max()

#let's print the information required originally
print(result.round(2)) #Columns of ages of people and how often they find themselves using social media
print(f'These are the people who gets distracted the most by social media while doing something else:\n{result[result == highest]}\nPeople aged: {result.idxmax()} Find themselves {result.max().round(2)} times distracted by social media while doing something else.')

