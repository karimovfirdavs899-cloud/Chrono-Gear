from flask import Flask, request
app = Flask(__name__)
@app.route('/lohin', methods = ['POST'])
def login():
    phone = request.form['phone']
    password = request.form['password']

    if phone == "+992936557800" and password == "1234":
        return "Хуш омадед!"
    else:
        return "Хато!"
app.run()