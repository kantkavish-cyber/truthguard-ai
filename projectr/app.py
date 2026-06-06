from flask import Flask, render_template, request, redirect, url_for, session, flash
from database.db import init_db, add_user, authenticate_user, get_user_by_id, add_history, get_history
from model.prediction import predict_news
import os
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

# Initialize database
init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        
        if add_user(name, email, password):
            flash('Registration successful! Please log in.', 'success')
            return redirect(url_for('login'))
        else:
            flash('Email already exists. Please try another.', 'danger')
            
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        user = authenticate_user(email, password)
        if user:
            session['user_id'] = user['user_id']
            session['name'] = user['name']
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid credentials. Please try again.', 'danger')
            
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        flash('Please log in to access the dashboard.', 'warning')
        return redirect(url_for('login'))
        
    history = get_history(session['user_id'])
    return render_template('dashboard.html', name=session['name'], history=history)

@app.route('/detect')
def detect():
    if 'user_id' not in session:
        flash('Please log in to use the detector.', 'warning')
        return redirect(url_for('login'))
    return render_template('detect.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'user_id' not in session:
        return redirect(url_for('login'))
        
    if request.method == 'POST':
        article_text = request.form['news_text']
        
        if not article_text.strip():
            flash('Please enter some text to analyze.', 'warning')
            return redirect(url_for('detect'))
            
        result = predict_news(article_text)
        
        if "error" in result:
            flash(result["error"], 'danger')
            return redirect(url_for('detect'))
            
        # Save to history
        add_history(session['user_id'], article_text[:100] + "...", result['prediction'], result['confidence_score'])
        
        return render_template('result.html', result=result)

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True)
