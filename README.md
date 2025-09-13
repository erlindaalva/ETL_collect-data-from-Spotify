
# 🎶 Spotify ETL & Data Analysis Project
📌 Description

This project implements an ETL pipeline (Extract, Transform, Load) in Python using the Spotify API to extract music data, transform it into a structured format, and analyze it with Data Analysis & Business Intelligence techniques.

The main goal is to practice skills in Python, data analysis, and visualization applied to a real-world dataset from Spotify.

⚙️ Technologies Used

Python 3.x

Pandas → data manipulation and analysis

Matplotlib & Seaborn → data visualization

Spotipy → Spotify API connection

dotenv → credentials management with .env file

📂 Project Workflow

Extract

Data collected from Spotify using the spotipy library.

Information retrieved: songs, popularity, artists, and countries.

Transform

Data cleaning and organization using pandas.

Export of processed results into top_vikingo.csv.

Load & Analysis

Import of the CSV into a Jupyter Notebook.

Data analysis and visualizations created with matplotlib and seaborn.

📊 Visualizations

*Distribution of Song Popularity → histogram
<img width="1366" height="768" alt="image" src="https://github.com/user-attachments/assets/1f078aa4-eb77-4041-b4c1-8103620b0944" />


*Top 3 Most Popular Songs → bar
<img width="1366" height="768" alt="image" src="https://github.com/user-attachments/assets/35053e80-2de2-477c-8a0c-763c0f08d5cb" />


*Average Popularity by Country → bar
<img width="1366" height="768" alt="image" src="https://github.com/user-attachments/assets/2904a9a4-9c7a-4657-b9fa-54292417cb8e" />


*Artists with the Most Songs in the Top → bar
<img width="1366" height="768" alt="image" src="https://github.com/user-attachments/assets/4c38bb75-1b39-4372-803b-2e55105ddae5" />


🔐 Security

Spotify API credentials (client_id, client_secret) are stored in a .env file to keep sensitive information safe and prevent exposure in the repository.

📈 Goal

Apply ETL, data analysis, and visualization techniques in a practical case using Spotify data, as part of a learning project in Business Intelligence.

👩‍💻 Author

Developed by Erlinda Alvarado as a practice project for Python, ETL, and Data Analysis.

