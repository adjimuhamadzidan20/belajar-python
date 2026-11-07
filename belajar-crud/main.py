from flask import Flask, render_template, request
app = Flask(__name__)

@app.route("/")
def beranda():
    konten = 'Selamat Datang!'
    return render_template('home.html', data = konten)

@app.route("/usia", methods =['GET','POST'])
def usia():
    konten = 'Periksa Usia Anda'
    if request.method == 'POST':
        tahunLahir = int(request.form['tahun_lahir'])
        tahunSekarang = 2026
        hasilUsia = tahunSekarang - tahunLahir
        return render_template('check.html', data = konten, usia = hasilUsia)
    
    return render_template('check.html', data = konten, usia = None)