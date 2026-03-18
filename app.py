from flask import Flask, render_template,request,redirect
from DBConnection import save_data

app = Flask(__name__)
@app.route('/',methods=['GET','POST'])
def home():
    if request.method == 'POST':
        number = request.form['number']
        name = request.form['name']
        course = request.form['course']
        semester = request.form['semester']
        payment = request.form['payment']
        date = request.form['date'] 
        formfees = request.form['formfees']
        semesterfees = request.form['semesterfees']
        admissionfees = request.form['admissionfees']
        annualfees = request.form['annualfees']
        examinationfees = request.form['examinationfees']
        busfees = request.form['busfees']
        totalfees = request.form['totalfees']

        save_data(number,name,course,semester,payment,date,formfees,semesterfees,admissionfees,annualfees,examinationfees,busfees,totalfees)
        return redirect("/dashboard")
    return render_template("register.html")  
    
@app.route('/dashboard')
def dashboard():
    return render_template("dashboard.html")  
      
if __name__ == "__main__":
    app.run(debug=True)          
