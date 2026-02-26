from flask import Flask, request, jsonify

app = Flask(__name__)

# contoh database palsu (RAM doang, restart hilang)
keys_db = {
    "ABC123": {"uses": 5}
}

@app.route("/get")
def get_data():
    key = request.args.get("key")

    if key not in keys_db:
        return jsonify({"error": "Key invalid"}), 403

    if keys_db[key]["uses"] <= 0:
        return jsonify({"error": "Key expired"}), 403

    keys_db[key]["uses"] -= 1

    return jsonify({
        "message": "Selamat datang wahai manusia penuh ambisi",
        "remaining": keys_db[key]["uses"]
    })


@app.route("/add")
def add_use():
    key = request.args.get("key")

    if key not in keys_db:
        return jsonify({"error": "Key invalid"}), 403

    keys_db[key]["uses"] += 1

    return jsonify({
        "message": "Uses berhasil ditambah",
        "remaining": keys_db[key]["uses"]
    })


if __name__ == "__main__":
    app.run()
