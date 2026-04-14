from flask import Flask,render_template,request

app=Flask(__name__)

@app.route('/home')
def index():
    return render_template("Regestration.html")


@app.route('/Register',methods=["POST"])
def Register():
    if request.method=="POST":
        name=request.form.get('name')
        age=request.form.get('age')
        email=request.form.get('email')
        return render_template('result.html',name=name,age=age,email=email)
    


if __name__=='__main__':
    app.run(debug=True,port=4848)
