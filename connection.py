from flask import Flask, render_template, request, redirect,Response
from flask_mysqldb import MySQL
import mysql.connector
from datetime import datetime

app = Flask(__name__)

db=mysql.connector.connect(host="localhost", user="root", password="", database="hospitalmanagement")
cur=db.cursor()

@app.route('/patientreport')
def home():
    
    return render_template('report.html')

@app.route('/submit_preport',methods=['POST'])
def submitreport():
    p_id=request.form.get('patient_id')
    p_name=request.form.get('patient_name')
    cur.execute("SELECT r_id,report_type,report_file FROM p_report WHERE patient_id=%s AND patient_name=%s",(p_id,p_name,))
    reports=cur.fetchall()
    return render_template('showreport.html',reports=reports)

@app.route('/showimage/<image_id>')
def showimage(image_id):
    return render_template('actualreport.html',image_id=image_id)


@app.route('/image/<int:image_id>')
def image(image_id):
    cur.execute("SELECT report_file FROM p_report WHERE r_id=%s",(image_id,))
    image_file=cur.fetchall()
    return Response(image_file[0],mimetype='image/jpg')

if __name__ == '__main__':
    app.run(debug=True)