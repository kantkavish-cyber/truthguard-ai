import pandas as pd
import numpy as np
import re
import string
import os
import pickle
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer, ENGLISH_STOP_WORDS
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns

def wordopt(text):
    text = text.lower()
    text = re.sub('\[.*?\]', '', text)
    text = re.sub("\\W"," ",text) 
    text = re.sub('https?://\S+|www\.\S+', '', text)
    text = re.sub('<.*?>+', '', text)
    text = re.sub('[%s]' % re.escape(string.punctuation), '', text)
    text = re.sub('\n', '', text)
    text = re.sub('\w*\d\w*', '', text)    
    return text

def preprocess_text(text):
    text = wordopt(text)
    stop_words = ENGLISH_STOP_WORDS
    word_tokens = text.split()
    # Simple stemming bypass for speed/reliability in dummy
    filtered_text = [w for w in word_tokens if not w in stop_words]
    return " ".join(filtered_text)

def plot_confusion_matrix(cm, model_name, path):
    plt.figure(figsize=(6, 4))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=['Fake', 'Real'], yticklabels=['Fake', 'Real'])
    plt.title(f'Confusion Matrix - {model_name}')
    plt.ylabel('Actual')
    plt.xlabel('Predicted')
    plt.tight_layout()
    plt.savefig(path)
    plt.close()

def plot_metrics(metrics_dict, path):
    df_metrics = pd.DataFrame(metrics_dict).T
    df_metrics.plot(kind='bar', figsize=(10, 6))
    plt.title('Model Comparison Metrics')
    plt.ylabel('Score')
    plt.ylim(0, 1.1)
    plt.xticks(rotation=0)
    plt.legend(loc='lower right')
    plt.tight_layout()
    plt.savefig(path)
    plt.close()

def main():
    print("Loading dataset...")
    try:
        df_true = pd.read_csv('../dataset/True.csv')
        df_fake = pd.read_csv('../dataset/Fake.csv')
    except FileNotFoundError:
        print("Dataset not found. Please run dataset/generate_dummy.py first.")
        return

    df_true['class'] = 1
    df_fake['class'] = 0

    df_marge = pd.concat([df_fake, df_true], axis=0)
    
    # Shuffle
    df = df_marge.sample(frac=1).reset_index(drop=True)
    
    print("Preprocessing text...")
    # Just combining title and text for better context
    df['text'] = df['title'] + " " + df['text']
    df = df.drop(['title', 'subject', 'date'], axis=1, errors='ignore')
    
    # For speed in dummy/test run, we preprocess. In real Kaggle dataset, this might take time.
    df['text'] = df['text'].apply(preprocess_text)

    x = df['text']
    y = df['class']

    print("Vectorizing...")
    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.25, random_state=42)

    vectorization = TfidfVectorizer()
    xv_train = vectorization.fit_transform(x_train)
    xv_test = vectorization.transform(x_test)

    models = {
        'Logistic Regression': LogisticRegression(),
        'Naive Bayes': MultinomialNB(),
        'Random Forest': RandomForestClassifier(random_state=42)
    }

    metrics = {}
    best_model = None
    best_acc = 0

    os.makedirs('../static/img', exist_ok=True)

    for name, model in models.items():
        print(f"Training {name}...")
        model.fit(xv_train, y_train)
        pred = model.predict(xv_test)
        
        acc = accuracy_score(y_test, pred)
        prec = precision_score(y_test, pred, zero_division=0)
        rec = recall_score(y_test, pred, zero_division=0)
        f1 = f1_score(y_test, pred, zero_division=0)
        cm = confusion_matrix(y_test, pred)
        
        metrics[name] = {
            'Accuracy': acc,
            'Precision': prec,
            'Recall': rec,
            'F1 Score': f1
        }
        
        print(f"{name} Results: Acc: {acc:.4f}, Prec: {prec:.4f}, Rec: {rec:.4f}, F1: {f1:.4f}")
        
        plot_confusion_matrix(cm, name, f'../static/img/cm_{name.replace(" ", "_")}.png')
        
        if acc > best_acc:
            best_acc = acc
            best_model = model

    plot_metrics(metrics, '../static/img/metrics_comparison.png')

    print(f"\nSaving Best Model (Accuracy: {best_acc:.4f}) and Vectorizer...")
    with open('model.pkl', 'wb') as f:
        pickle.dump(best_model, f)
    with open('vectorizer.pkl', 'wb') as f:
        pickle.dump(vectorization, f)
        
    print("Training complete! Assets saved in model/ and static/img/")

if __name__ == '__main__':
    # ensure running from model directory
    current_dir = os.path.basename(os.getcwd())
    if current_dir != 'model':
        os.chdir('model')
    main()
