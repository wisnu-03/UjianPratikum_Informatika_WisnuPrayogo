from flask import Flask, render_template, request, redirect, url_for, session, flash
from models import User, KategoriKendaraan, Parkir
from pymysql.err import IntegrityError
from datetime import datetime
import math

app = Flask(__name__)
app.secret_key = 'parkir-secret'

def login_required():
    return 'user' in session

def admin_only():
    return session.get('role') == 'admin'

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = User.login(
            request.form['username'],
            request.form['password']
        )
        if user:
            session['user'] = user['username']
            session['role'] = user['role']
            session['id_user'] = user['id_user']
            flash('Login berhasil', 'success')
            return redirect(url_for('home'))
        flash('Login gagal', 'danger')
    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        role = request.form['role']
        
        try:
            User.create(username, password, role)
            flash('Akun berhasil dibuat! Silakan login.', 'success')
            return redirect(url_for('login'))
        except Exception as e:
            flash('Username sudah terpakai, ganti yang lain.', 'danger')
            return redirect(url_for('register'))

    return render_template('register.html')

@app.route('/')
def home():
    if not login_required():
        return redirect(url_for('login'))
    semua_parkir = Parkir.all()
    jumlah_parkir = len(semua_parkir)
    total_uang = 0
    for p in semua_parkir:
        if p['biaya'] is not None:
            total_uang += p['biaya']

    return render_template(
        'home.html', 
        role=session['role'], 
        total_parkir=jumlah_parkir, 
        pendapatan=total_uang          
    )

@app.route('/kategori', methods=['GET', 'POST'])
def kategori():
    if not login_required() or not admin_only():
        return redirect(url_for('home'))

    if request.method == 'POST':
        KategoriKendaraan.create(
            request.form['nama_kategori'],
            request.form['keterangan']
        )
        flash('Kategori ditambahkan', 'success')
        return redirect(url_for('kategori'))

    return render_template('kategori.html', kategori=KategoriKendaraan.all())


@app.route('/kategori/edit/<int:id>', methods=['GET', 'POST'])
def edit_kategori(id):
    if not login_required() or not admin_only():
        return redirect(url_for('home'))

    kategori = KategoriKendaraan.get(id)

    if request.method == 'POST':
        KategoriKendaraan.update(
            id,
            request.form['nama_kategori'],
            request.form['keterangan']
        )
        flash('Kategori diupdate', 'warning')
        return redirect(url_for('kategori'))

    return render_template('edit_kategori.html', kategori=kategori)


@app.route('/kategori/delete/<int:id>')
def delete_kategori(id):
    if not login_required() or not admin_only():
        return redirect(url_for('home'))

    try:
        KategoriKendaraan.delete(id)
        flash('Kategori berhasil dihapus', 'success')
    except IntegrityError:
        flash('Gagal hapus! Kategori ini sedang digunakan di data Parkir.', 'danger')

    return redirect(url_for('kategori'))

@app.route('/parkir', methods=['GET', 'POST'])
def parkir():
    if not login_required():
        return redirect(url_for('login'))

    if request.method == 'POST':
        Parkir.masuk(
            request.form['plat'],
            request.form['id_kategori'],
            session['id_user']
        )
        flash('Parkir masuk berhasil', 'success')
        return redirect(url_for('parkir'))

    return render_template(
        'parkir.html',
        data=Parkir.all(),
        kategori=KategoriKendaraan.all()
    )

@app.route('/parkir/edit/<int:id_parkir>', methods=['GET', 'POST'])
def edit_parkir(id_parkir):
    if not login_required():
        return redirect(url_for('login'))
    data_parkir = Parkir.get(id_parkir)
    
    if request.method == 'POST':
        Parkir.update(
            id_parkir,
            request.form['plat'],
            request.form['id_kategori']
        )
        flash('Data parkir berhasil diperbarui', 'success')
        return redirect(url_for('parkir'))
    
    return render_template('edit_parkir.html', 
                           parkir=data_parkir, 
                           kategori=KategoriKendaraan.all())


@app.route('/parkir/keluar/<int:id_parkir>')
def parkir_keluar(id_parkir):
    if not login_required():
        return redirect(url_for('login'))
    data_parkir = Parkir.get(id_parkir)
    if not data_parkir:
        flash('Data tidak ditemukan', 'danger')
        return redirect(url_for('parkir'))
    waktu_masuk = data_parkir['waktu_masuk']
    waktu_keluar = datetime.now()             
    selisih = waktu_keluar - waktu_masuk  
    total_detik = selisih.total_seconds()     
    total_jam = math.ceil(total_detik / 3600) 
    if total_jam < 1:
        total_jam = 1   
    tarif_per_jam = 3000
    biaya_akhir = total_jam * tarif_per_jam
    Parkir.keluar(id_parkir, biaya_akhir)
    flash(f'Kendaraan keluar. Durasi: {total_jam} Jam. Biaya: Rp {biaya_akhir:,}', 'success')
    return redirect(url_for('parkir'))

@app.route('/parkir/delete/<int:id_parkir>')  
def delete_parkir(id_parkir):                  
    if not login_required() or not admin_only():
        return redirect(url_for('home'))

    Parkir.delete(id_parkir)                   
    flash('Data parkir dihapus', 'danger')
    return redirect(url_for('parkir'))


if __name__ == '__main__':
    app.run(debug=True)
