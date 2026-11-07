from flask import Flask, render_template, request, redirect
import mysql.connector
app = Flask(__name__)
app.config['TEMPLATES_AUTO_RELOAD'] = True

# koneksi database
dbconn = mysql.connector.connect(
    host = 'localhost',
    user = 'root',
    password = '',
    database = 'crud_python'
)
cursor = dbconn.cursor(dictionary = True)

# menampilkan seluruh data
@app.route("/")
def index():
    sqlUser = "SELECT * FROM users"
    cursor.execute(sqlUser)
    dataUser = cursor.fetchall()

    sqlPegawai = "SELECT * FROM employs"
    cursor.execute(sqlPegawai)
    dataPegawai = cursor.fetchall()

    sqlDepartemen = "SELECT * FROM departement"
    cursor.execute(sqlDepartemen)
    dataDepartemen = cursor.fetchall()

    return render_template('content.html', user = dataUser, employ = dataPegawai, depart = dataDepartemen)

# CRUD USER
@app.route("/add_users", methods = ['GET', 'POST'])
def add_user():
    if request.method == 'POST':
        nama = request.form['nama_user']
        umur = int(request.form['umur_user'])
        alamat = request.form['alamat_user']

        sql = "INSERT INTO users (nama_lengkap, alamat, umur) VALUES (%s, %s, %s)"
        cursor.execute(sql, (nama, alamat, umur))
        dbconn.commit()
        return redirect('/')
    
    return render_template('users/add.html')

@app.route("/edit_users/<int:id>", methods = ['GET', 'POST'])
def edit_user(id):
    if request.method == 'POST':
        nama = request.form['nama_user']
        umur = request.form['umur_user']
        alamat = request.form['alamat_user']

        sqlUpdate = "UPDATE users SET nama_lengkap = %s, alamat = %s, umur = %s WHERE id = %s"
        cursor.execute(sqlUpdate, (nama, alamat, umur, id))
        dbconn.commit()
        return redirect('/')

    sqlId = "SELECT * FROM users WHERE id = %s"
    cursor.execute(sqlId, (id,))
    dataUser = cursor.fetchone()
    return render_template('users/edit.html', user = dataUser)

@app.route("/delete_users/<int:id>")
def delete_user(id):
    sqlDelete = "DELETE FROM users WHERE id = %s"
    cursor.execute(sqlDelete, (id,))
    dbconn.commit()
    return redirect('/')

# CRUD PEGAWAI
@app.route("/add_pegawai", methods = ['GET', 'POST'])
def add_pegawai():
    if request.method == 'POST':
        nama = request.form['nama_pegawai']
        jabatan = request.form['jabatan']
        divisi = request.form['divisi']
        email = request.form['email']

        sql = "INSERT INTO employs (nama_pegawai, jabatan, divisi, email) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, (nama, jabatan, divisi, email))
        dbconn.commit()
        return redirect('/')
    
    return render_template('pegawai/add.html')

@app.route("/edit_pegawai/<int:id>", methods = ['GET', 'POST'])
def edit_pegawai(id):
    if request.method == 'POST':
        nama = request.form['nama_pegawai']
        jabatan = request.form['jabatan']
        divisi = request.form['divisi']
        email = request.form['email']

        sqlUpdate = "UPDATE employs SET nama_pegawai = %s, jabatan = %s, divisi = %s, email = %s WHERE id = %s"
        cursor.execute(sqlUpdate, (nama, jabatan, divisi, email, id))
        dbconn.commit()
        return redirect('/')

    sqlId = "SELECT * FROM employs WHERE id = %s"
    cursor.execute(sqlId, (id,))
    dataPegawai = cursor.fetchone()
    return render_template('pegawai/edit.html', pegawai = dataPegawai)

@app.route("/delete_pegawai/<int:id>")
def delete_pegawai(id):
    sqlDelete = "DELETE FROM employs WHERE id = %s"
    cursor.execute(sqlDelete, (id,))
    dbconn.commit()
    return redirect('/')

# CRUD DEPARTEMEN
@app.route("/add_depart", methods = ['GET', 'POST'])
def add_depart():
    if request.method == 'POST':
        namaDivisi = request.form['nama_divisi']
        jumlah = request.form['jumlah']

        sql = "INSERT INTO departement (nama_divisi, jumlah_pegawai) VALUES (%s, %s)"
        cursor.execute(sql, (namaDivisi, jumlah))
        dbconn.commit()
        return redirect('/')
    
    return render_template('departemen/add.html')

@app.route("/edit_depart/<int:id>", methods = ['GET', 'POST'])
def edit_depart(id):
    if request.method == 'POST':
        namaDivisi = request.form['nama_divisi']
        jumlah = request.form['jumlah']

        sqlUpdate = "UPDATE departement SET nama_divisi = %s, jumlah_pegawai = %s WHERE id = %s"
        cursor.execute(sqlUpdate, (namaDivisi, jumlah, id))
        dbconn.commit()
        return redirect('/')

    sqlId = "SELECT * FROM departement WHERE id = %s"
    cursor.execute(sqlId, (id,))
    dataDepart = cursor.fetchone()
    return render_template('departemen/edit.html', depart = dataDepart)

@app.route("/delete_depart/<int:id>")
def delete_depart(id):
    sqlDelete = "DELETE FROM departement WHERE id = %s"
    cursor.execute(sqlDelete, (id,))
    dbconn.commit()
    return redirect('/')
    
if __name__ == "__main__":
    app.run(debug=True)