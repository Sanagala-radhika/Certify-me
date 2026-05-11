from flask import Flask, request, jsonify

app = Flask(__name__)
users = []

@app.route("/")
def home():
    return "Backend is running"
@app.route("/signup", methods=["POST"])
def signup():
    data = request.json

    for u in users:
        if u["email"] == data["email"]:
            return jsonify({"error": "User already exists"}), 400

    users.append({
        "name": data["name"],
        "email": data["email"],
        "password": data["password"]
    })

    return jsonify({"message": "Signup successful"})
@app.route("/login", methods=["POST"])
def login():
    data = request.json

    for u in users:
        if u["email"] == data["email"] and u["password"] == data["password"]:
            return jsonify({"message": "Login successful"})

    return jsonify({"error": "Invalid email or password"}), 401


if __name__ == "__main__":
    app.run(debug=True)
