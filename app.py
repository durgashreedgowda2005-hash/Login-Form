from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/')
def login():
    return render_template('login.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    return redirect(url_for('welcome', username=name))

@app.route('/welcome')
def welcome():
    username = request.args.get('username')
    return render_template('welcome.html', name=username)

if __name__ == '__main__':
    app.run(debug=True, use_reloader=False, port=8000)