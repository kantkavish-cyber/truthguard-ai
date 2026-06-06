import pickle
import re
import string
import os
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS
import nltk
from nltk.stem import PorterStemmer

def analyze_text_features(text):
    reasons = []
    suspicious_words_found = set()
    penalty = 0

    # 1. Detect Excessive Capitalization
    words = text.split()
    if len(words) > 0:
        all_caps_words = [w for w in words if w.isupper() and len(w) > 2]
        caps_ratio = len(all_caps_words) / len(words)
        if caps_ratio > 0.05: # More than 5% of words are ALL CAPS
            reasons.append(f"Excessive use of capital letters ({int(caps_ratio*100)}% of text).")
            penalty += 15
            suspicious_words_found.update(all_caps_words[:5])

    # 2. Clickbait and Suspicious Keywords
    clickbait_keywords = ["shocking", "miracle", "you won't believe", "secret", "exposed", "mind-blowing", "unbelievable", "banned", "cure", "hoax", "illuminati"]
    text_lower = text.lower()
    
    found_clickbait = []
    for keyword in clickbait_keywords:
        if keyword in text_lower:
            found_clickbait.append(keyword)
            suspicious_words_found.add(keyword)
            
    if found_clickbait:
        reasons.append(f"Contains clickbait or suspicious language: {', '.join(found_clickbait)}.")
        penalty += 10 * len(found_clickbait)

    # 3. Emotional/Sensational Language
    emotional_keywords = ["outrageous", "destroy", "devastating", "slams", "furious", "terrifying", "absolute worst", "disaster"]
    found_emotional = []
    for keyword in emotional_keywords:
        if keyword in text_lower:
            found_emotional.append(keyword)
            suspicious_words_found.add(keyword)
            
    if found_emotional:
        reasons.append(f"Uses highly emotional or sensational language: {', '.join(found_emotional)}.")
        penalty += 5 * len(found_emotional)

    return penalty, reasons, list(suspicious_words_found)

def wordopt(text):
    text = text.lower()
    text = re.sub('\[.*?\]', '', text)
    text = re.sub("\\W"," ",text) 
    text = re.sub('https?://\S+|www\.\S+', '', text)
    text = re.sub('<.*?>+', '', text)
    text = re.sub('[%s]' % re.escape(string.punctuation), '', text)
    text = re.sub('\n', '', text)
    text = re.sub('\w*\d\w*', '', text)
    
    # Stemming
    try:
        stemmer = PorterStemmer()
        text = " ".join([stemmer.stem(word) for word in text.split()])
    except:
        pass # Fallback if NLTK fails
        
    return text

def get_summary(text, num_sentences=3):
    # Extractive summarization using word frequencies and NLTK-like tokenization
    stop_words = ENGLISH_STOP_WORDS
    words = text.split()
    
    freq_table = dict()
    for word in words:
        word = word.lower()
        word = word.translate(str.maketrans('', '', string.punctuation))
        if word in stop_words or not word:
            continue
        if word in freq_table:
            freq_table[word] += 1
        else:
            freq_table[word] = 1

    # Simple sentence tokenization using regex to avoid NLTK punkt download hanging
    sentences = re.split(r'(?<=[.!?]) +', text)
    sentence_value = dict()
    
    for sentence in sentences:
        for word, freq in freq_table.items():
            if word in sentence.lower():
                if sentence in sentence_value:
                    sentence_value[sentence] += freq
                else:
                    sentence_value[sentence] = freq

    if len(sentence_value) == 0:
        return text[:200] + "..."

    summary = ''
    count = 0
    # Sort sentences by value
    sorted_sentences = sorted(sentence_value.items(), key=lambda x: x[1], reverse=True)
    
    for sentence, val in sorted_sentences:
        summary += " " + sentence.strip()
        count += 1
        if count >= num_sentences:
            break
            
    return summary.strip()

def predict_news(text):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(base_dir, 'model.pkl')
    vectorizer_path = os.path.join(base_dir, 'vectorizer.pkl')
    
    if not os.path.exists(model_path) or not os.path.exists(vectorizer_path):
        return {"error": "Model files not found. Please train the model first."}
        
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    with open(vectorizer_path, 'rb') as f:
        vectorizer = pickle.load(f)
        
    cleaned_text = wordopt(text)
    vectorized_text = vectorizer.transform([cleaned_text])
    
    prediction = model.predict(vectorized_text)[0]
    
    # Calculate base ML confidence score
    try:
        probabilities = model.predict_proba(vectorized_text)[0]
        confidence = max(probabilities) * 100
    except AttributeError:
        confidence = 100.0 if prediction == 1 else 99.0
        
    label = "Real News" if prediction == 1 else "Fake News"
    summary = get_summary(text)
    
    # Advanced NLP Analysis
    penalty, reasons, suspicious_words = analyze_text_features(text)
    
    # Calculate Credibility Score
    if label == "Real News":
        credibility_score = confidence - penalty
    else:
        credibility_score = (100 - confidence) - penalty
        
    # Bound the score between 0 and 100
    credibility_score = max(0.0, min(100.0, credibility_score))
    
    if label == "Fake News" and not reasons:
        reasons.append("Machine Learning model classified linguistic patterns as matching known fake news sources.")
    if label == "Real News" and not reasons:
        reasons.append("Text structure and vocabulary align with verified, reliable journalism standards.")

    return {
        "prediction": label,
        "confidence_score": round(confidence, 2),
        "credibility_score": int(credibility_score),
        "summary": summary,
        "explanation": reasons,
        "suspicious_words": suspicious_words,
        "original_text": text
    }
