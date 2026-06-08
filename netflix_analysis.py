import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

file_path = 'netflix_titles.csv'
if not os.path.exists(file_path):
    print(f"Помилка: Файл {file_path} не знайдено в директорії проєкту!")
    exit()

df = pd.read_csv(file_path)

df['country'] = df['country'].fillna('Unknown')
df['rating'] = df['rating'].fillna(df['rating'].mode()[0])
df.dropna(subset=['date_added'], inplace=True)

df['date_added'] = pd.to_datetime(df['date_added'].str.strip(), format='mixed')
df['year_added'] = df['date_added'].dt.year

countries = df['country'].str.split(', ').explode().value_counts().head(10)

movies = df[df['type'] == 'Movie'].copy()
movies['duration_min'] = pd.to_numeric(movies['duration'].str.replace(' min', '', regex=False), errors='coerce')

avg_duration = movies['duration_min'].mean()
print(f"Середня тривалість фільму: {avg_duration:.2f} хвилин")

sns.set_theme(style="whitegrid")
plt.figure(figsize=(10, 6))
sns.barplot(x=countries.values, y=countries.index, palette='rocket')
plt.title('Топ-10 країн за обсягом контенту')
plt.xlabel('Кількість проєктів')
plt.tight_layout()
plt.savefig('top_countries.png') 
plt.show()

plt.figure(figsize=(10, 6))
sns.histplot(movies['duration_min'].dropna(), bins=30, kde=True, color='orange')
plt.title('Розподіл тривалості фільмів')
plt.xlabel('Тривалість (хв)')
plt.tight_layout()
plt.savefig('duration_distribution.png') 
plt.show()

plt.figure(figsize=(6, 6))
df['type'].value_counts().plot(kind='pie', autopct='%1.1f%%', colors=['#66b3ff', '#99ff99'])
plt.title('Частка Movie vs TV Show')
plt.ylabel('')
plt.tight_layout()
plt.savefig('content_type.png') 
plt.show()
