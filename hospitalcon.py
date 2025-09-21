from flask import *
from flask_mysqldb import MySQL

app = Flask(__name__)

app.config['MYSQL_HOST'] = 'localhost'       
app.config['MYSQL_USER'] = 'root'             
app.config['MYSQL_PASSWORD'] = ''  
app.config['MYSQL_DB'] = 'hospitalmanagement'

mysql = MySQL(app)

@app.route('/')
def start():
    return render_template('start.html')

@app.route('/login')
def login():
    return render_template('patient form.html')

@app.route('/submit',methods=['POST'])
def submit():
    p_id=request.form.get('p_id')
    fname=request.form.get('firstname')
    lname=request.form.get('lastname')
    dob=request.form.get('dob')
    gender=request.form.get('gender')
    phone=request.form.get('phone')
    address=request.form.get('address')
    email=request.form.get('email')
    regdate=request.form.get('regdate')

    cur=mysql.connection.cursor()
    exec= "INSERT INTO patients (patient_id,first_name,last_name,Dob,Gender,Phone_no,Address,Email,Registrationdate	) VALUES (%s, %s,%s, %s,%s, %s,%s, %s,%s)"
    values=(p_id,fname,lname,dob,gender,phone,address,email,regdate)
    cur.execute(exec, values)
    mysql.connection.commit()              
    cur.close()                            

    return redirect(url_for('login'))      

if __name__ == '__main__':
    app.run(debug=True)

