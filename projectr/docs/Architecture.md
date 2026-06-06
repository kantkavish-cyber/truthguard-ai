# System Architecture & Diagrams Explanation

## 1. Architecture Diagram
**Description:**
The Architecture Diagram represents the high-level structural design of the Fake News Detector. It follows a classic 3-tier architecture:
- **Presentation Tier (Client):** The web browser where the user interacts with the UI (HTML/CSS/JS). It sends HTTP requests to the server.
- **Application Tier (Server):** The Flask application which handles routing, user session management, and business logic. It bridges the gap between the user, the database, and the ML models.
- **Data & AI Tier:** Contains the SQLite Database (for storing user profiles and history) and the pre-trained Machine Learning model (`model.pkl` and `vectorizer.pkl`) which performs the actual text classification.

## 2. Data Flow Diagram (DFD)
**Description:**
The DFD illustrates how data moves through the system.
- **Level 0 (Context Diagram):** Shows the User as an external entity inputting an "Article Text" into the "Fake News System," which returns a "Result & Summary."
- **Level 1:** Breaks down the process:
  1. User submits text -> Web Server.
  2. Web Server sends text -> NLP Preprocessing Unit.
  3. Preprocessed Text -> TF-IDF Vectorizer.
  4. Vectorized Data -> ML Classifier.
  5. Classifier returns prediction & confidence -> Web Server.
  6. Web Server stores record -> Database.
  7. Web Server returns formatted response -> User Interface.

## 3. Use Case Diagram
**Description:**
The Use Case Diagram defines the interactions between the actors (users) and the system.
- **Actor:** Student/User
- **Use Cases:**
  - **Register/Login:** User creates an account or logs in.
  - **Input Article:** User pastes news text.
  - **Analyze Article:** System runs ML prediction (Includes: Preprocessing, Vectorization).
  - **View Results:** User sees Fake/Real tag, Confidence Score, and Summary.
  - **View Dashboard:** User views past detection history.
  - **Logout:** User ends session.

## 4. ER (Entity-Relationship) Diagram
**Description:**
The ER Diagram models the logical structure of the database.
- **Entity: Users**
  - Attributes: `user_id` (Primary Key), `name`, `email`, `password`.
- **Entity: Detection_History**
  - Attributes: `history_id` (Primary Key), `user_id` (Foreign Key), `article`, `prediction`, `confidence_score`, `date`.
- **Relationship:** A One-to-Many relationship exists between `Users` and `Detection_History`. One User can have multiple history records, but each history record belongs to exactly one User.

## 5. Workflow Diagram
**Description:**
The Workflow Diagram is a flowchart showing the step-by-step algorithmic execution for a single prediction.
1. Start.
2. User inputs text.
3. Check: Is text empty? If Yes, show error. If No, proceed.
4. Function `wordopt()` cleans text (removes URLs, punctuation).
5. Stop words removed and text stemmed.
6. Vectorizer transforms text into numeric array.
7. Model `.predict()` calculates class (0 or 1).
8. Model `.predict_proba()` calculates confidence %.
9. Summarizer function generates 3-sentence summary.
10. System packages Prediction, Score, and Summary.
11. UI renders Result Page.
12. End.
