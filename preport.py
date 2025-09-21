from flask import Flask, render_template, request, redirect
import mysql.connector
import os

app = Flask(__name__)

db=mysql.connector.connect(host="localhost",user="root",password="",database="hospitalmanagement")
cur=db.cursor()

@app.route('/')
def index():
    return render_template('patient_report.html')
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

if __name__ == '__main__':
    app.run(debug=True)