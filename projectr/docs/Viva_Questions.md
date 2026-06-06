# Viva Questions and Answers

## Part 1: Technical Viva Questions (50 Questions)

1. **What is the primary objective of this project?**
   To detect whether a given news article is fake or real using Machine Learning and NLP.
2. **What programming language was used for the backend?**
   Python.
3. **Which web framework did you use and why?**
   Flask, because it is lightweight, easy to set up, and integrates seamlessly with Python ML libraries.
4. **What is Natural Language Processing (NLP)?**
   A branch of AI that helps computers understand, interpret, and manipulate human language.
5. **What dataset did you use for training?**
   The "Fake and Real News Dataset" from Kaggle.
6. **What is Data Preprocessing in NLP?**
   Cleaning raw text to make it suitable for a machine learning model.
7. **Why do we remove stop words?**
   Stop words (like 'is', 'the') occur frequently but carry little meaning. Removing them reduces noise and dimensionality.
8. **What is Tokenization?**
   The process of breaking a string of text into individual units called tokens (usually words).
9. **Explain Stemming.**
   Reducing a word to its base or root form (e.g., 'fishing' becomes 'fish').
10. **What stemmer did you use?**
    Porter Stemmer from the NLTK library.
11. **What is TF-IDF?**
    Term Frequency-Inverse Document Frequency. It evaluates how relevant a word is to a document in a collection of documents.
12. **Why use TF-IDF instead of simple Count Vectorization?**
    Count vectorization only counts frequency, while TF-IDF penalizes highly frequent words across all documents, highlighting words unique to specific texts.
13. **Which ML algorithms did you compare?**
    Logistic Regression, Naive Bayes, and Random Forest.
14. **How does Logistic Regression work for text classification?**
    It predicts the probability of a categorical dependent variable (Real or Fake) based on independent variables (TF-IDF features).
15. **Why is Naive Bayes popular for text classification?**
    It assumes features are independent, which simplifies computation, and works very well with high-dimensional data like text.
16. **What is a Random Forest?**
    An ensemble learning method that constructs a multitude of decision trees and outputs the mode of their classes.
17. **Which evaluation metrics did you use?**
    Accuracy, Precision, Recall, and F1-Score.
18. **What is Accuracy?**
    The ratio of correctly predicted observations to the total observations.
19. **What is Precision?**
    The ratio of correctly predicted positive observations to the total predicted positives (minimizes false positives).
20. **What is Recall?**
    The ratio of correctly predicted positive observations to all observations in the actual class (minimizes false negatives).
21. **What is the F1-Score?**
    The weighted average of Precision and Recall.
22. **What is a Confusion Matrix?**
    A table used to describe the performance of a classification model (True Positives, False Positives, True Negatives, False Negatives).
23. **How do you handle overfitting?**
    By using techniques like cross-validation, regularization (in Logistic Regression), or limiting tree depth (in Random Forest).
24. **How does the system generate the 'Confidence Score'?**
    By using the `predict_proba()` function of the scikit-learn model, which outputs the probability of the prediction.
25. **How is the summary generated?**
    Using NLTK for extractive summarization based on word frequency scoring.
26. **What is extractive vs. abstractive summarization?**
    Extractive pulls exact sentences from the text; abstractive generates new sentences. We used extractive.
27. **What database did you use?**
    SQLite.
28. **Why SQLite?**
    It is lightweight, file-based, and requires no separate server setup, perfect for a Flask project.
29. **What is stored in the database?**
    User credentials (hashed) and their detection history.
30. **How did you secure user passwords?**
    Using `generate_password_hash` from `werkzeug.security`.
31. **What is Flask `session`?**
    A dictionary-like object that stores data across requests, used here to keep users logged in.
32. **What is Bootstrap?**
    A popular CSS framework for developing responsive and mobile-first websites.
33. **What is the purpose of `requirements.txt`?**
    It lists all the Python dependencies required to run the project.
34. **What is Pickle in Python?**
    A module used for serializing and de-serializing a Python object structure, used to save our trained ML model.
35. **Why save the vectorizer as well as the model?**
    Because new text must be transformed using the exact same vocabulary features used during training.
36. **How does the frontend communicate with the backend?**
    Via HTTP GET and POST requests using Flask routes.
37. **What is Jinja2?**
    The templating engine used by Flask to render dynamic HTML pages.
38. **How is Dark Mode implemented?**
    Using CSS variables (`:root` and `[data-theme="dark"]`) toggled via JavaScript.
39. **What is Glassmorphism?**
    A UI design trend characterized by semi-transparent backgrounds with a blur effect.
40. **Can the model detect sarcasm?**
    No, standard TF-IDF models struggle with sarcasm as they lack deep contextual understanding.
41. **How long did it take to train the model?**
    (Depends on hardware), usually a few minutes for standard algorithms on this dataset.
42. **What is a Pandas DataFrame?**
    A 2-dimensional labeled data structure with columns of potentially different types.
43. **How did you combine the True and Fake datasets?**
    Added a label column to each, then used `pd.concat()`.
44. **Why do we shuffle the dataset?**
    To ensure the model doesn't learn any unintended patterns based on the order of the data.
45. **What is `train_test_split`?**
    A scikit-learn function that splits arrays or matrices into random train and test subsets.
46. **What percentage of data was used for testing?**
    25%.
47. **What challenges did you face during development?**
    Integrating the ML model with the web framework and ensuring fast prediction times.
48. **How can the model be improved?**
    By using word embeddings (Word2Vec) or Deep Learning models like LSTM or BERT.
49. **How would you deploy this project?**
    Using platforms like Render, Heroku, or IBM Cloud by defining the environment and run commands.
50. **What is the `__name__ == '__main__'` block for?**
    It ensures that the Flask app runs only if the script is executed directly, not if it's imported as a module.

---

## Part 2: HR / General Project Viva Questions (50 Questions)

1. Tell me about yourself.
2. Why did you choose this specific project topic?
3. What is the real-world application of your project?
4. How did you divide the work if you were in a team?
5. What was your specific role in this project?
6. Which part of the project did you find most challenging?
7. How did you overcome that challenge?
8. Why did you choose Python over other languages?
9. Why did you use Flask instead of Django?
10. Did you refer to any IEEE papers for this project?
11. How is your project different from existing fact-checking websites?
12. What was the most interesting thing you learned while doing this project?
13. How do you handle criticism regarding your project's limitations?
14. If you had one more month, what feature would you add?
15. Explain your project in layman's terms.
16. How did you manage your time during development?
17. Did you face any issues with the dataset?
18. How did you ensure your UI is user-friendly?
19. What is the business value of this project?
20. Have you thought about commercializing this application?
21. What happens if the input text is not in English?
22. Are there any ethical concerns regarding AI detecting "truth"?
23. How did you learn the technologies used in this project?
24. Did you use any version control? (e.g., Git)
25. How do you handle server errors in your application?
26. What was the feedback from your mentor?
27. How confident are you in your model's accuracy?
28. Describe a moment you felt stuck and how you got out of it.
29. Why did you include a dark mode?
30. What is the significance of the credibility meter?
31. How does the summary feature help students?
32. What makes this "for students" specifically?
33. Did you use any external APIs?
34. How did you structure your code?
35. What IDE did you use for development?
36. Did you test your application? How?
37. How would this system perform on a mobile browser?
38. Have you deployed this project live?
39. What is Cloud Computing and how does it relate to your project deployment?
40. How did you design the database schema?
41. What would you do differently if you started the project over today?
42. How does fake news impact society currently?
43. Can this tool be used by journalists?
44. How scalable is your application?
45. What are the memory constraints of loading ML models in a web app?
46. Did you write the CSS from scratch or use templates?
47. What is your favorite feature of this project?
48. How do you plan to showcase this project on your resume?
49. Where do you see AI heading in the next 5 years regarding media?
50. Are you satisfied with the final outcome of the project?
