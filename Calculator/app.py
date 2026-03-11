from flask import Flask, render_template, request
app = Flask(__name__) # create a Flask application instance
@app.route('/', methods=['GET', 'POST'])
def calculator():
    result = None

    if request.method =='POST':
        num1 = float(request.form['num1'])
        num2 = float(request.form['num2'])

        oper = request.form['operation']

        if oper == 'add':
            result = num1 + num2

        elif oper == 'subtract':
            result = num1 - num2

        elif oper == 'multiply':
            result = num1 * num2

        elif oper == 'divide':
            result = num1 / num2

        else:
            result ="Invalid operation"


    return render_template('index.html', result=result) # render the HTML template with the result

if __name__ == '__main__':
    app.run(debug=True) # run the Flask application in debug mode
    

