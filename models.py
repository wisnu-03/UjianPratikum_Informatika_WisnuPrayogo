import pymysql
from werkzeug.security import generate_password_hash, check_password_hash

class Database:
    def __init__(self):
        self.conn = pymysql.connect(
            host='localhost',
            user='root',
            password='',
            database='db_parkir',
            cursorclass=pymysql.cursors.DictCursor,
            autocommit=True
        )

    def execute(self, sql, params=None):
        with self.conn.cursor() as cur:
            cur.execute(sql, params)
            return cur.rowcount

    def fetchall(self, sql, params=None):
        with self.conn.cursor() as cur:
            cur.execute(sql, params)
            return cur.fetchall()

    def fetchone(self, sql, params=None):
        with self.conn.cursor() as cur:
            cur.execute(sql, params)
            return cur.fetchone()


db = Database()

class User:
    @staticmethod
    def create(username, password, role):
        hashed = generate_password_hash(password)
        sql = "INSERT INTO users (username, password, role) VALUES (%s,%s,%s)"
        return db.execute(sql, (username, hashed, role))

    @staticmethod
    def login(username, password):
        user = db.fetchone("SELECT * FROM users WHERE username=%s", (username,))
        if user and check_password_hash(user['password'], password):
            return user
        return None

class KategoriKendaraan:
    @staticmethod
    def all():
        return db.fetchall("SELECT * FROM kategori_kendaraan ORDER BY id_kategori DESC")

    @staticmethod
    def get(id_kategori):
        return db.fetchone(
            "SELECT * FROM kategori_kendaraan WHERE id_kategori=%s",
            (id_kategori,)
        )

    @staticmethod
    def create(nama, keterangan):
        sql = "INSERT INTO kategori_kendaraan (nama_kategori, keterangan) VALUES (%s,%s)"
        return db.execute(sql, (nama, keterangan))

    @staticmethod
    def update(id_kategori, nama, keterangan):
        sql = """
        UPDATE kategori_kendaraan
        SET nama_kategori=%s, keterangan=%s
        WHERE id_kategori=%s
        """
        return db.execute(sql, (nama, keterangan, id_kategori))

    @staticmethod
    def delete(id_kategori):
        return db.execute(
            "DELETE FROM kategori_kendaraan WHERE id_kategori=%s",
            (id_kategori,)
        )

class Parkir:
    @staticmethod
    def all():
        sql = """
        SELECT p.*, k.nama_kategori, u.username AS petugas
        FROM parkir p
        JOIN kategori_kendaraan k ON p.id_kategori = k.id_kategori
        JOIN users u ON p.id_petugas = u.id_user
        ORDER BY p.id_parkir DESC
        """
        return db.fetchall(sql)
    
    @staticmethod
    def update(id_parkir, plat, id_kategori):
        sql = """
        UPDATE parkir 
        SET plat_nomor=%s, id_kategori=%s 
        WHERE id_parkir=%s
        """
        return db.execute(sql, (plat, id_kategori, id_parkir))

    @staticmethod
    def get(id_parkir):
        return db.fetchone(
            "SELECT * FROM parkir WHERE id_parkir=%s",
            (id_parkir,)
        )

    @staticmethod
    def masuk(plat, id_kategori, id_petugas):
        sql = """
        INSERT INTO parkir (plat_nomor, id_kategori, waktu_masuk, id_petugas)
        VALUES (%s,%s,NOW(),%s)
        """
        return db.execute(sql, (plat, id_kategori, id_petugas))

    @staticmethod
    def keluar(id_parkir, biaya):
        sql = """
        UPDATE parkir
        SET waktu_keluar=NOW(), biaya=%s
        WHERE id_parkir=%s
        """
        return db.execute(sql, (biaya, id_parkir))

    @staticmethod
    def delete(id_parkir):
        return db.execute(
            "DELETE FROM parkir WHERE id_parkir=%s",
            (id_parkir,)
        )
