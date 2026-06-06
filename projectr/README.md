# Fake News Detector for Students 🕵️‍♂️📰

An AI-powered web application built to help students instantly verify the credibility of digital news articles. By leveraging Machine Learning and Natural Language Processing, this tool combats the spread of misinformation by classifying text as "Real" or "Fake" and generating concise summaries.

## 🌟 Features

- **Instant Detection**: Classify news articles as Fake or Real in real-time.
- **Credibility Meter**: View the AI's confidence score in its prediction.
- **Auto-Summarization**: Get a quick, extractive summary of long articles.
- **User Dashboard**: Track your past detections and history securely.
- **Modern UI**: Fully responsive design with Dark Mode and Glassmorphism effects.

## 🛠️ Technology Stack

- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Backend**: Python, Flask
- **Machine Learning**: Scikit-Learn (Logistic Regression, Naive Bayes, Random Forest)
- **NLP**: NLTK (TF-IDF, Stemming, Tokenization)
- **Database**: SQLite

## 📁 Folder Structure

```
FakeNewsDetector/
│
├── app.py                  # Main Flask application entry point
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
│
├── dataset/                # Datasets for training
│   ├── generate_dummy.py   # Script to generate a small test dataset
│   ├── True.csv            # Real news data (generate or place here)
│   └── Fake.csv            # Fake news data (generate or place here)
│
├── model/                  # Machine Learning logic
│   ├── train.py            # Script to train models and save .pkl files
│   ├── prediction.py       # Prediction and summarization logic
│   ├── model.pkl           # Saved trained model (Generated)
│   └── vectorizer.pkl      # Saved TF-IDF vectorizer (Generated)
│
├── database/               # Database management
│   ├── db.py               # SQLite connection and queries
│   └── fakenews.db         # Database file (Generated automatically)
│
├── static/                 # Static assets (CSS, JS, Images)
│   ├── css/style.css       
│   ├── js/main.js          
│   └── img/                # Generated metric graphs
│
├── templates/              # HTML Templates
│   ├── base.html           # Base layout
│   ├── index.html          # Landing page
│   ├── login.html          
│   ├── register.html       
│   ├── detect.html         # Input interface
│   ├── result.html         # Results and summary display
│   ├── dashboard.html      # User history
│   └── about.html          
│
└── docs/                   # Complete Project Documentation
    ├── IBM_Project_Documentation.md
    ├── Presentation.md
    ├── Viva_Questions.md
    ├── Resume.md
    ├── Architecture.md
    └── Deployment.md
```

## 🚀 Installation & Setup

Follow these steps to run the project locally.

### 1. Clone the repository
```bash
git clone <your-repository-url>
cd projectr
```

### 2. Create a Virtual Environment (Optional but recommended)
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup the Dataset
If you don't have the 100MB Kaggle dataset downloaded, you can generate a small dummy dataset to test the pipeline:
```bash
python dataset/generate_dummy.py
```

### 5. Train the Model
Train the machine learning models and save the required `.pkl` files.
```bash
cd model
python train.py
cd ..
```
*Note: This will output metrics and save `model.pkl` and `vectorizer.pkl` in the `model` folder.*

### 6. Run the Application
Start the Flask development server:
```bash
python app.py
```

### 7. Access the App
Open your web browser and navigate to: `http://localhost:5000`

## 📸 Screenshots

*(To be added by user: Place screenshots of your running app here)*
- **Landing Page:** Showcasing the UI.
- **Results Page:** Showing the Credibility Meter.
- **Dashboard:** Showing the history table.

## 🤝 Contributing
Contributions, issues, and feature requests are welcome!

## 📝 License
This project is for educational purposes.
