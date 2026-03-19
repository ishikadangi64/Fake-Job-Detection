# Fake Job Detection System

## Overview

While applying for jobs online, I noticed that many listings look suspicious or ask for unnecessary details. To explore this problem, I built a simple system that tries to identify whether a job post might be fake based on its content.

This project uses basic machine learning techniques to analyze job descriptions and classify them as real or potentially fraudulent.

---

## Features

* Takes job description input from the user
* Analyzes text using NLP techniques
* Predicts whether the job is real or fake
* Displays the result instantly through a web interface
* Uses simple rules to highlight risky patterns (like asking for money)

---

## Technologies Used

* Python
* Scikit-learn
* Pandas, NumPy
* Django (for web interface)

---

## How It Works

The model is trained on job posting data. I used TF-IDF to convert text into numerical form and then applied a Logistic Regression model for classification.

Along with this, I added a few rule-based checks (for example, detecting words related to fees or urgent hiring) to improve the results.

---

## How to Run

1. Clone the repository

```bash id="a1b2c3"
git clone https://github.com/your-username/fake-job-detection.git
cd fake-job-detection
```

2. Install dependencies

```bash id="d4e5f6"
pip install -r requirements.txt
```

3. Run the project

```bash id="g7h8i9"
python manage.py runserver
```

4. Open in browser
   http://127.0.0.1:8000/

---

## Future Improvements

* Improve model accuracy using advanced algorithms
* Add user authentication
* Provide explanation for predictions
* Deploy the project online

---

## Why I Built This

I wanted to understand how machine learning can be applied to real-world problems. Job fraud is something many people face, so this project is my attempt to work on a practical and useful solution.

---

## Author

Ishika Chaudhary
