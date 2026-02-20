from flask import Flask, request, jsonify
import pickle

app = Flask(__name__)

model = pickle.load(open("model.pkl", "rb"))

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json["text"]
    prediction = model.predict([data])
    return jsonify({"result": str(prediction[0])})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
