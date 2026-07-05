# 📚 Smart Book Recommendation System

A professional Python-based **Book Recommendation System** with an interactive **Tkinter GUI** that recommends books based on a user's interests. The project uses a CSV dataset and a simple content-based recommendation approach by matching user interests with book tags.

---

# ✨ Features

* 📖 Smart book recommendations based on user interests
* 🖥️ User-friendly graphical interface (Tkinter)
* 📂 CSV-based book dataset
* 🔍 Content-based recommendation algorithm
* 📊 Recommendation score for each book
* ⚡ Fast and lightweight
* 🧹 Clear and reusable code structure
* 👤 Personalized recommendations using user name

---

# 🛠 Technologies Used

* Python 3
* Tkinter
* Pandas
* CSV Dataset

---

# 📂 Project Structure

```text
Smart-Book-Recommendation-System/
│
├── gui.py
├── recommendation.py
├── dataset_books.csv
├── README.md
└── requirements.txt
```

---

# 🚀 How It Works

1. Enter your name.
2. Enter your book interests (e.g., Python, AI, History, Fiction).
3. Click **Recommend Books**.
4. The system analyzes the dataset and matches your interests with book tags.
5. The top recommended books are displayed along with their categories and recommendation scores.

---

# 📸 Application Features

* User-friendly GUI
* Personalized welcome message
* Top 5 book recommendations
* Recommendation score indicator
* Progress bar
* Clear button to reset inputs

---

# ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/yourusername/smart-book-recommendation-system.git
```

### Move into the project folder

```bash
cd smart-book-recommendation-system
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
python gui.py
```

---

# 📦 Requirements

```text
pandas
```

*(Tkinter is included with most standard Python installations.)*

---

# 🧠 Recommendation Algorithm

The recommendation engine follows a simple content-based approach:

* Reads the book dataset from a CSV file.
* Converts user interests into lowercase.
* Compares user interests with book tags.
* Assigns a recommendation score based on tag matches.
* Sorts books by score.
* Displays the top 5 matching books.

---

# 📊 Sample Output

```text
Hello, Talha!

=======================================================

📚 Book : Python Crash Course
📂 Category : Programming
⭐ Score : 3

--------------------------------------------------

📚 Book : Artificial Intelligence Basics
📂 Category : AI
⭐ Score : 2
```

---

# 🎯 Learning Outcomes

This project demonstrates:

* Python Programming
* Object-Oriented Programming (OOP)
* GUI Development with Tkinter
* Data Processing with Pandas
* CSV File Handling
* Content-Based Recommendation Systems
* Modular Programming

---

# 🚀 Future Improvements

* Machine Learning-based recommendations
* Collaborative Filtering
* User Login System
* Book Cover Images
* SQLite/MySQL Database
* Search and Filter Options
* Dark Mode
* Export Recommendations to PDF
* Web Version using Flask or Django

---

# 👨‍💻 Author

**Muhammad Talha**

AI & Python Developer

---

# 📄 License

This project is developed for educational and learning purposes.

---

# ⭐ Support

If you found this project useful, please consider giving it a **⭐ Star** on GitHub.

Your support and feedback are greatly appreciated!
