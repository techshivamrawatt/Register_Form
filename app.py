from flask import Flask, render_template,request,redirect
from DBConnection import save_data,view_fees_Record

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/register")
def register():
    return render_template("register.html")    

@app.route('/submit',methods=['POST'])
def submit():
    number = request.form.get("number")
    name = request.form.get('name')
    course = request.form.get("course")
    semester = request.form.get("semester")
    payment = request.form.get("payment")
    date = request.form.get("date")
    formfees = request.form.get("formfees")
    semesterfees = request.form.get("semesterfees")
    admissionfees = request.form.get("admissionfees")
    annualfees = request.form.get("annualfees")
    examinationfees = request.form.get("examinationfees")
    busfees = request.form.get("busfees")
    totalfees = request.form.get("totalfees")
    save_data(number,name,course,semester,payment,date,formfees,semesterfees,admissionfees,annualfees,examinationfees,busfees,totalfees)
    return render_template("dashboard.html")

@app.route("/view", methods=["GET"])
def view():
    datas = view_fees_Record()
    return render_template("students_data.html", datas=datas)    
      

      
if __name__ == "__main__":
    app.run(debug=True)          
