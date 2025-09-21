from flask import *
import mysql.connector 
import os
from datetime import datetime


app= Flask(__name__)

db=mysql.connector.connect(host="localhost", user="root", password="Akashsql2001", database="hospitalmanagement")
cur=db.cursor()

@app.route('/')
def login():
    return render_template('login.html')

@app.route('/loginsubmit', methods=['POST'])
def loginsubmit():
    username=request.form.get('username')
    password=request.form.get('password')

    qry="SELECT id FROM admin WHERE name=%s AND password=%s"
    cur.execute(qry,(username,password,))
    response=cur.fetchone()

    if response :
        return redirect(url_for('index'))
    else:
        return Response("you enter wrong credential")

@app.route('/index')
def index():
    current_month=datetime.now().month
    sql="SELECT * FROM holiday WHERE MONTH(dates)=%s"
    cur = db.cursor()
    cur.execute(sql,(current_month,))
    holidays=cur.fetchall()
    print (holidays)
    return render_template('index.html',holidays=holidays) 

@app.route('/patientform')
def pform():
    return render_template('patient form.html')

@app.route('/submit', methods=['POST'])
def submit():
    name=request.form.get('name')
    reason=request.form.get('reason')
    gender=request.form.get('gender')
    department=request.form.get('dpart')
    regdate=request.form.get('regdate')
    age=request.form.get('age')
    pno=request.form.get('phone')
    address=request.form.get('address')
    email=request.form.get('email')

    query = "INSERT INTO patients (name, age, Gender, Phone_no,	Address, Email,	Registrationdate, reason,department) VALUES (%s, %s,%s, %s,%s,%s, %s,%s,%s)"
    cur.execute(query, (name,age,gender,pno,address,email,regdate,reason,department,))
    db.commit()
    p_lastid=cur.lastrowid
    return redirect(url_for('printform',p_lastid=p_lastid))

@app.route('/printform/<int:p_lastid>',methods=['GET'])
def printform(p_lastid):
    query="SELECT * FROM patients WHERE patient_id=%s"
    p_lid=p_lastid
    cur.execute(query,(p_lid,))
    patient=cur.fetchone()
    print(patient)
    return render_template('printform.html',patient=patient)

@app.route('/doctorinfo')
def doctorinfo():
    return render_template('doctorinfo.html')

@app.route('/view-doctor')
def view_doctor():
    return render_template('doctorview.html')

@app.route('/insert-doctor')
def insert_doctor():
    return render_template('insertdoctor.html')

@app.route('/view_submit_doctor',methods=['post'])
def submit_doctor():
    d_id=request.form.get('doctor_id')
    d_name=request.form.get('doctor_name')

    qry="SELECT doctors.name,doctors.speciality,doctors.Phone_no,departments.dept_name,doctors.time_slot FROM doctors INNER JOIN departments ON departments.Depart_id=doctors.Depart_id WHERE  doctors.Doctor_id=%s AND doctors.name=%s "
    cur.execute(qry,(d_id,d_name,))
    doctor=cur.fetchone()
    
    if doctor:
        html=f"""
        <h1>doctor info</h1>
            <p><strong>DOCTOR NAME:</strong>{doctor[0]}</p>
            <p><strong>SPECIALITY:</strong>{doctor[1]}</p>
            <p><strong>PHONE_NO:</strong>{doctor[2]}</p>
            <p><strong>DEPARTMENT:</strong>{doctor[3]}</p>
            <p><strong>TIME-SLOT:</strong>{doctor[4]}</p>"""
    else:
        html = "<h2>No doctor found with the provided ID and Name.</h2>"
    
    return Response(html,mimetype='text/html')

@app.route('/insert_submit_doctor',methods=['post'])
def insert_submit_doctor():
    
    d_name=request.form.get('d_name')
    d_Speciality=request.form.get('d_speciality')
    d_Email=request.form.get('d_Email')
    d_depart_id=request.form.get('d_depart_id')
    d_Phone_no=request.form.get('d_phone')
    d_joining_date=request.form.get('d_joiningdate')
    d_time_slot=request.form.get('d_timeslot')
    d_degree=request.form.get('d_degree')
    d_address=request.form.get('d_address')

    qry="INSERT INTO doctors(name,Speciality,Email,Depart_id,Phone_no,joining_date,time_slot,degree,address) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s);"
    cur.execute(qry,(d_name,d_Speciality,d_Email,d_depart_id,d_Phone_no,d_joining_date,d_time_slot,d_degree,d_address,))
    db.commit()
    return render_template('insertdoctor.html')

@app.route('/shuffle_time')
def shuffle_time():
    timeslot={"12pm-8pm":"4am-12pm","8pm-4am":"12pm-8pm","4am-12pm":"8pm-4am"}
    cur.execute("SELECT Doctor_id, time_slot FROM doctors")
    rows=cur.fetchall()

    for x in rows:
        d_id=x[0]
        current_timeslot=x[1]

        if current_timeslot in timeslot:
            new_timeslot=timeslot[current_timeslot]
            cur.execute("UPDATE doctors SET time_slot=%s WHERE Doctor_id=%s",(new_timeslot,d_id,))
    
    db.commit()
    return redirect(url_for('index'))

@app.route('/patientreport')
def home():
    
    return render_template('insertview_report.html')

@app.route('/insert_report')
def insert_report():
    return render_template('insert_report.html')

@app.route('/view_report')
def view_report():
    return render_template('view_report.html')


@app.route('/upload', methods=['POST'])
def upload():
    
    p_id=request.form.get('patient_id')
    p_name=request.form.get('patient_name')
    r_type=request.form.get('report_type')
    depart=request.form.get('uploaded_by')
    file = request.files['image']
    filename = file.filename
    image_data = file.read()
    # Insert into DB
    query = "INSERT INTO p_report (patient_id,patient_name,report_type,uploaded_by,report_file) VALUES (%s, %s,%s, %s,%s)"
    cur.execute(query, (p_id,p_name,r_type,depart, image_data))
    db.commit()
    return "Image uploaded successfully!"

@app.route('/view_reportlist',methods=['POST'])
def submitreport():
    p_id=request.form.get('patient_id')
    p_name=request.form.get('patient_name')
    cur.execute("SELECT r_id,report_type,report_file FROM p_report WHERE patient_id=%s AND patient_name=%s",(p_id,p_name,))
    reports=cur.fetchall()
    return render_template('show_reportlist.html',reports=reports)

@app.route('/showimage/<image_id>')
def showimage(image_id):
    return render_template('actualreport.html',image_id=image_id)


@app.route('/image/<int:image_id>')
def image(image_id):
    cur.execute("SELECT report_file FROM p_report WHERE r_id=%s",(image_id,))
    image_file=cur.fetchall()
    return Response(image_file[0],mimetype='image/jpg')


#bed allotment

@app.route('/bed_allotment', methods=['GET'])
def bed_allotment():
    cur.execute("SELECT ward_type , available_seat FROM ward_bed ")
    records=cur.fetchall()
    return render_template('bed_allotpatient.html',records=records)

if __name__ == '__main__':
    app.run(debug=True,port=5001)
    