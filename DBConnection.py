import sqlite3

def save_data(number,name,course,semester,payment,date,formfees,semesterfees,admissionfees,annualfees,examinationfees,busfees,totalfees):
    conn = sqlite3.connect('MP_Record.db')
    cursor = conn.cursor()
    query = '''
    CREATE TABLE IF NOT EXISTS fees (
    number INTEGER,
    name TEXT,
    course TEXT,
    semester TEXT,
    payment TEXT,
    date TEXT,
    formfees INTEGER,
    semesterfees INTEGER,
    admissionfees INTEGER,
    annualfees INTEGER,
    examinationfees INTEGER,
    busfees INTEGER,
    totalfees INTEGER
    )
    '''

    cursor.execute(query)

    cursor.execute('''
    INSERT INTO fees (number,name,course,semester,payment,date,formfees,semesterfees,admissionfees,annualfees,examinationfees,busfees,totalfees)
    VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)
    ''',(number,name,course,semester,payment,date,formfees,semesterfees,admissionfees,annualfees,examinationfees,busfees,totalfees))

    conn.commit()
    conn.close()

def view_fees_Record():
    conn = sqlite3.connect('MP_Record.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM fees")
    data = cursor.fetchall()
    print("Recipt\t|\tName\t|\tCourse\t|\tSemester\t|\tPayment Mode\t|\tDate\t|\tForm Fees\t|")
    for row in data:
        print(row)

    conn.close()

# view_fees_Record()        
