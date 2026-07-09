FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN pip install flask scikit-learn nltk numpy joblib
RUN python -c "import nltk; nltk.download('stopwords'); nltk.download('punkt')"
EXPOSE 7860
CMD ["python", "-c", "from app import app; app.run(host='0.0.0.0', port=7860)"]