import psycopg2

conn = psycopg2.connect(database="flask_db", host="localhost", user="postgres", password="root", port="5432")
cursor = conn.cursor()

cursor.execute('''DROP TABLE IF EXISTS USERS;''')
cursor.execute('''CREATE TABLE USERS (ID SERIAL PRIMARY KEY, NAME VARCHAR(255) NOT NULL); ''')
cursor.execute(''' INSERT INTO USERS (NAME) VALUES ('GUSTAVO'),('JOÃO'),('MARIA')''')

conn.commit()
conn.close()
cursor.close()