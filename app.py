from flask import Flask, redirect, url_for, request, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = request.form['nm']
        return redirect(url_for('success', name=user))
    else:
        return redirect(url_for('index'))

@app.route('/success/<name>')
def success(name):
    return f'<h1>Welcome {name}</h1>'

if __name__ == '__main__':
    app.run(debug=True)