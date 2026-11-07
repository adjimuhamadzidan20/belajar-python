import mysql.connector as mysql

host = "localhost"
username = "root"
password = ""

database = mysql.connect(
    host = host,
    user = username,
    password = password
)

cursor = database.cursor()

# membuat database baru
# createDB = "CREATE DATABASE crud_pythondb"
# cursor.execute(createDB)

# menampilkan semua database
database.database = "crud_pythondb"
# cursor.execute("SHOW DATABASES")
# data = cursor.fetchall()

# membuat tabel baru
# createTabel = "CREATE TABLE data_pelanggan " \
# "(id int PRIMARY KEY AUTO_INCREMENT NOT NULL, nama varchar(100) NOT NULL, " \
# "alamat text NOT NULL, tanggal date NOT NULL);"
# cursor.execute(createTabel)
# database.commit()

# menampilkan semua tabel
# cursor.execute("DESC data_pelanggan")
# data = cursor.fetchall()

# menambah data baru
insertData = "INSERT INTO data_pelanggan VALUES ('', 'Ahmad', 'Jakarta Timur', '12-09-2026')"
# cursor.execute(insertData)
# database.commit()

# cursor.execute("TRUNCATE TABLE data_pelanggan")

# menampilkan seluruh isi data
showData = "SELECT * FROM data_pelanggan"
cursor.execute(showData)
data = cursor.fetchall()
for baris in data:
    print(baris)
