import sqlite3
import os

class History:
    def __init__(self, db_name="rulers.db"):
        self.db_name = db_name

    def create_tables(self):
        con = sqlite3.connect(self.db_name)
        cur = con.cursor()

        cur.execute("""
            CREATE TABLE IF NOT EXISTS rulers_info(
                ruler_id INTEGER PRIMARY KEY,
                name TEXT,
                years_of_government TEXT,
                dynasty TEXT
            )
        """)

        cur.execute("""
            CREATE TABLE IF NOT EXISTS rulers_picture(
                ruler_id INTEGER PRIMARY KEY,
                picture TEXT
            )
        """)

        con.commit()
        con.close()

    def fill_rulers(self):
        con = sqlite3.connect(self.db_name)
        cur = con.cursor()
        rulers = [
            (1, 'Иван III', '1440—1505', 'Рюриковичи'),
            (2, 'Василий III', '1505—1533', 'Рюриковичи'),
            (3, 'Иван IV Грозный', '1533—1584', 'Рюриковичи'),
            (4, 'Фёдор Иванович', '1584—1598', 'Рюриковичи'),
            (5, 'Борис Годунов', '1598—1605', 'Годуновы'),
            (6, 'Фёдор Борисович', '1605', 'Годуновы'),
            (7, 'Лжедмитрий I', '1605—1606', 'Самозванец'),
            (8, 'Василий Шуйский', '1606—1612', 'Шуйские'),
            (9, 'Михаил Фёдорович', '1613—1645', 'Романовы'),
            (10, 'Алексей Михайлович', '1645—1676', 'Романовы'),
            (11, 'Фёдор Алексеевич', '1676—1682', 'Романовы'),
            (12, 'Иван V', '1682—1696', 'Романовы'),
            (13, 'Пётр I', '1682—1725', 'Романовы'),
            (14, 'Екатерина I', '1725—1727', 'Романовы'),
            (15, 'Пётр II', '1727—1730', 'Романовы'),
            (16, 'Анна Иоановна', '1730—1740', 'Романовы'),
            (17, 'Иван VI', '1740—1741', 'Романовы'),
            (18, 'Елизавета Петровна', '1741—1761', 'Романовы'),
            (19, 'Пётр III', '1761—1762', 'Романовы'),
            (20, 'Екатерина II', '1762—1796', 'Романовы'),
            (21, 'Павел I', '1796—1801', 'Романовы'),
            (22, 'Александр I', '1801—1825', 'Романовы'),
            (23, 'Николай I', '1825—1855', 'Романовы'),
            (24, 'Александр II', '1855—1881', 'Романовы'),
            (25, 'Александр III', '1881—1894', 'Романовы'),
            (26, 'Николай II', '1894—1917', 'Романовы')
        ]

        cur.executemany("""
            INSERT OR IGNORE INTO rulers_info
            (ruler_id, name, years_of_government, dynasty)
            VALUES (?, ?, ?, ?)
        """, rulers)

        con.commit()
        con.close()

    def fill_pictures(self):
        con = sqlite3.connect(self.db_name)
        cur = con.cursor()

        base_path = r"c:\Python\course_3\lesson_16.01.26\rulers_foto"

        pictures = [
            (1, os.path.join(base_path, "250px-Ivan_III_of_Russia_3.jpg")),
            (2, os.path.join(base_path, "Vasiliy3_titularnik.jpg")),
            (3, os.path.join(base_path, "Ivan_grozny_frame.jpg.webp")),
            (4, os.path.join(base_path, "250px-Tsarskiy_titulyarnik_feodor_iv.jpg")),
            (5, os.path.join(base_path, "Boris_Godunov.jpg")),
            (6, os.path.join(base_path, "Feodor_II_of_Russia,_17th_century.png")),
            (7, os.path.join(base_path, "lghedmitriy.jpg")),
            (8, os.path.join(base_path, "Vasily_shuysky.jpg")),
            (9, os.path.join(base_path, "Michael_titularnik.jpg")),
            (10, os.path.join(base_path, "Aleksey_titularnik.jpg")),
            (11, os.path.join(base_path, "250px-Feodor_III_of_Russia.jpg")),
            (12, os.path.join(base_path, "Ivan_V.jpg")),
            (13, os.path.join(base_path, "Peter_I._Портрет_царя_Петра_I_(прижизненый)._худ.Moor_v1.jpg")),
            (14, os.path.join(base_path, "250px-Catherine_I_of_Russia_1725.jpg")),
            (15, os.path.join(base_path, "Peter_II_by_G.Molchanov_(18_c.,_Tretyakov_gallery).jpg")),
            (16, os.path.join(base_path, "Anna_Ioannovna_(Kuskovo).jpg")),
            (17, os.path.join(base_path, "Ivan_VI_Antonovich_(Oranienbaum).jpg")),
            (18, os.path.join(base_path, "Elizabeth_of_Russia_by_L.Tocque_(18_c.,_Tretyakov_gallery).jpg")),
            (19, os.path.join(base_path, "250px-Peter_III_by_anonymous_after_Rokotov_(Hermitage).jpg")),
            (20, os.path.join(base_path, "Catherine_II_by_J.B.Lampi_(Deutsches_Historisches_Museum).jpg")),
            (21, os.path.join(base_path, "Emperor_Paul_I_of_Russia.png")),
            (22, os.path.join(base_path, "Alexander_I_of_Russia_by_G.Dawe_(1826,_Peterhof)-crop.jpg")),
            (23, os.path.join(base_path, "Botman_-_Emperor_Nicholas_I_(cropped).jpg")),
            (24, os.path.join(base_path, "Alexander_II_of_Russia_photo.jpg")),
            (25, os.path.join(base_path, "Zar_Alejandro_III.jpg")),
            (26, os.path.join(base_path, "Nicholas_II,_att._Vsevolod_Strekalovskiy_(1910s,_Hillwood_museum).jpg"))
        ]

        cur.executemany("""
            INSERT OR REPLACE INTO rulers_picture
            (ruler_id, picture)
            VALUES (?, ?)
        """, pictures)

        con.commit()
        con.close()

    def get_rulers_by_dynasty(self, dynasty):
        con = sqlite3.connect(self.db_name)
        cur = con.cursor()
        cur.execute("""
            SELECT rulers_info.name,
                   rulers_info.years_of_government,
                   rulers_picture.picture
            FROM rulers_info
            LEFT JOIN rulers_picture
                ON rulers_info.ruler_id = rulers_picture.ruler_id
            WHERE rulers_info.dynasty = ?
            ORDER BY rulers_info.ruler_id
        """, (dynasty,))
        rows = cur.fetchall()
        con.close()
        return rows

if __name__ == "__main__":
    db = History("rulers.db")
    db.create_tables()
    db.fill_rulers()
    db.fill_pictures()