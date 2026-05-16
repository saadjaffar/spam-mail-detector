from flask import Flask, request, render_template
import joblib
import threading
import datetime

app = Flask(__name__)

# Load the trained model and vectorizer
model = joblib.load('nlp model.pkl')
transform = joblib.load('transform.pkl')

# ── Threading: log every prediction in background ──────────────────
log_lock = threading.Lock()

def log_prediction_to_file(message, result):
    """
    Runs in a SEPARATE THREAD — logs predictions without slowing the app.
    This demonstrates threading: the main thread returns the result to the
    user immediately, while this thread handles file writing in background.
    """
    with log_lock:
        with open("prediction_log.txt", "a") as f:
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"[{timestamp}] | Result: {result} | Message: {message[:80]}\n")

# ───────────────────────────────────────────────────────────────────

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/predict', methods=['POST'])
def predict():
    message = request.form.get('message', '').strip()

    if not message:
        return render_template('home.html', error="Please enter a message first.")

    # Vectorize and predict
    data = transform.transform([message])
    prediction = model.predict(data)[0]

    if prediction == 1:
        label = "SPAM"
        icon = "🚫"
    else:
        label = "Not Spam (Ham)"
        icon = "✅"

    # Start background thread — logs without blocking the response
    t = threading.Thread(
        target=log_prediction_to_file,
        args=(message, label),
        daemon=True
    )
    t.start()

    return render_template('result.html', prediction=label, icon=icon, message=message)

if __name__ == '__main__':
    app.run(debug=True)