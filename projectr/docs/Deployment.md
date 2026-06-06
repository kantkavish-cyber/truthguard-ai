# Deployment Guide

This guide provides step-by-step instructions on how to deploy the "Fake News Detector" application to cloud platforms: Render and IBM Cloud.

---

## 1. Deploying on Render (Recommended for Free Tier)

Render is a modern cloud provider that makes it extremely easy to deploy Python/Flask applications.

### Prerequisites
- A GitHub account.
- Your project pushed to a GitHub repository.
- Make sure `requirements.txt` is in the root directory.
- Ensure you have a WSGI server configured (like `gunicorn`). Add `gunicorn==21.2.0` to your `requirements.txt`.

### Step-by-Step Instructions

1. **Sign Up/Log In:** Go to [Render.com](https://render.com/) and sign in with your GitHub account.
2. **Create New Web Service:** Click on the "New" button and select "Web Service".
3. **Connect Repository:** Connect your GitHub account and select the repository containing your project.
4. **Configure Service Details:**
   - **Name:** Choose a name for your app (e.g., `fake-news-detector`).
   - **Region:** Select the region closest to you.
   - **Branch:** `main` (or whichever branch you use).
   - **Runtime:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app` (This tells Render to use gunicorn to serve your Flask app).
5. **Environment Variables:**
   - Click "Advanced".
   - Add an environment variable if needed (e.g., `PYTHON_VERSION` set to `3.10.0`).
6. **Deploy:** Select the "Free" instance type and click "Create Web Service".
7. **Wait for Build:** Render will now clone your repo, install requirements, and start the app. It may take a few minutes.
8. **Live URL:** Once the deployment is complete, Render will provide a URL (e.g., `https://fake-news-detector.onrender.com`). Your app is now live!

---

## 2. Deploying on IBM Cloud (Cloud Foundry / Code Engine)

IBM Cloud provides robust enterprise-grade hosting. For a Flask app, you can use IBM Cloud Code Engine (Container-based) or Cloud Foundry. We will outline the Code Engine approach as it is the modern standard.

### Prerequisites
- An IBM Cloud account.
- IBM Cloud CLI installed on your local machine.
- Docker installed locally (to containerize the app).
- Create a `Dockerfile` in the root of your project:

```dockerfile
# Dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
# Download NLTK data during build
RUN python -m nltk.downloader punkt stopwords
COPY . .
EXPOSE 8080
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "app:app"]
```

### Step-by-Step Instructions

1. **Login to IBM Cloud CLI:**
   Open your terminal and run:
   ```bash
   ibmcloud login
   ```
2. **Target a Resource Group:**
   ```bash
   ibmcloud target -g Default
   ```
3. **Build the Docker Image locally:**
   ```bash
   docker build -t fake-news-app .
   ```
4. **Push Image to IBM Cloud Container Registry (ICR):**
   - Log in to ICR: `ibmcloud cr login`
   - Create a namespace: `ibmcloud cr namespace-add mynamespace`
   - Tag your image: `docker tag fake-news-app us.icr.io/mynamespace/fake-news-app:v1`
   - Push the image: `docker push us.icr.io/mynamespace/fake-news-app:v1`
5. **Deploy to Code Engine:**
   - Open the IBM Cloud Console in your browser.
   - Search for "Code Engine" and select "Projects".
   - Create a new project.
   - Inside the project, click "Create application".
   - Under "Code", select "Container image".
   - Select your registry, namespace, and image (`fake-news-app:v1`).
   - Leave port as `8080` (as defined in the Dockerfile).
   - Click "Create".
6. **Live URL:** Once the application is deployed, IBM Cloud will generate a public URL. Click "Test application" or copy the "Application URL" to view your live Fake News Detector.
