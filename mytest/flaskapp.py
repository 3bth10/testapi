from flask import Flask  , jsonify , request


app = Flask(__name__)

@app.route('/')
def myapi ():
    return jsonify(
        [
            {'id' : 1},
            {'num' : [o+1  for o in range (0,100)]},
            {'name' :'moussa'},
        ])
@app.route('/send' , methods=['POST'])
def sedd():
    data = request.get_json()
    print(data)
    return jsonify({"message": "Data received successfully", "your_data": data})


@app.route('/add' , methods=['POST'])
def add():
    data = request.get_json(force=True)
    print(data)
    n1= (data['num1'])
    n2 = (data['num2'])
    return jsonify({"message": "Data received successfully", 're' : n1+n2})


if __name__ =='__main__': 
    app.run(debug=True)