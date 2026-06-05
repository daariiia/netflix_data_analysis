import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('netflix_titles.csv')
df['country'] = df['country'].fillna('Unknown')
df['rating'] = df['rating'].fillna(df['rating'].mode()[0])
df.dropna(subset=['date_added'], inplace=True)
df['date_added'] = df['date_added'].str.strip()
df['date_added'] = pd.to_datetime(df['date_added'], format='mixed')
df['year_added'] = df['date_added'].dt.year
movies = df[df['type'] == 'Movie'].copy()
movies['duration_min'] = movies['duration'].str.replace(' min', '').fillna(0).astype(int)

print(f"Середня тривалість фільму: {movies['duration_min'].mean():.2f} хвилин")

sns.set_theme(style="whitegrid")

plt.figure(figsize=(6, 6))
df['type'].value_counts().plot(kind='pie', autopct='%1.1f%%', colors=['#66b3ff', '#99ff99'])
plt.title('Частка Movie vs TV Show')
plt.show()

plt.figure(figsize=(10, 5))
df.groupby('year_added').size().plot(kind='line', marker='o', color='purple')
plt.title('Динаміка додавання контенту на Netflix (по роках)')
plt.show()

genres = df['listed_in'].str.split(', ').explode().value_counts().head(10)
plt.figure(figsize=(10, 6))
sns.barplot(x=genres.values, y=genres.index, palette='viridis')
plt.title('Топ-10 жанрів на Netflix')
plt.show()

countries = df['country'].value_counts().head(10)
plt.figure(figsize=(10, 6))
sns.barplot(x=countries.values, y=countries.index, palette='rocket')
plt.title('Топ-10 країн за обсягом контенту')
plt.show()

plt.figure(figsize=(10, 5))
sns.histplot(movies['duration_min'], bins=30, kde=True, color='orange')
plt.title('Розподіл тривалості фільмів')
plt.show()

plt.figure(figsize=(10, 5))
sns.barplot(x=df['rating'].value_counts().index, y=df['rating'].value_counts().values, palette='magma')
plt.title('Розподіл контенту за віковими рейтингами')
plt.xticks(rotation=45)
plt.show()