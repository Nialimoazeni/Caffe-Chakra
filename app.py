from flask import Flask, render_template, request, redirect, url_for
app = Flask(__name__)
@app.route('/')
def home():
    return render_template('index.html')
@app.route('/cafe')
def cafe():
    return render_template('cafe.html')


@app.route('/shop')
def shop():
    return render_template('shop.html')

@app.route('/reserver', methods=['POST'])
def resereve():
    name =request.form['name']
    phone = request.form['phone']
    data = request.form['data']
    time = request.form['time']
    #ذخیره در دیتابیس
    return redirect(url_for('home'))
if __name__ == '__main__':
    app.run(debug=True)