from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/like")
def like():
    uid = request.args.get("uid")

    if not uid:
        return jsonify({"status": "error", "msg": "UID missing"})

    return jsonify({
        "status": "success",
        "uid": uid,
        "likes_added": 100
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
