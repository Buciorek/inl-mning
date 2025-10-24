from flask import Flask, flash, render_template, request, redirect, url_for, session

import os
import mysql.connector 


app = Flask(__name__)
app.secret_key = 'supersecretkey'  



DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'classicmodels'
}


def get_db_connection():
    """
    Skapar en databasanslutning och returnerar den.
    """
    return mysql.connector.connect(**DB_CONFIG)




@app.route('/')
def start():
    return render_template('home.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST': 
        username = request.form['username']
        password = request.form['password']


        print(username)
        print(password)

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users")

        rows = cursor.fetchall()

        for row in rows:
            print(row)
            if row['username'] == username and row['password'] == password:
                session['username'] = username
                return render_template('home.html')
        

        cursor.close()
        conn.close()
            
    return render_template('login.html')



@app.route('/logout')
def logout():
    session.pop('username')
    return redirect(url_for('start'))


if __name__ == '__main__':
    app.run(debug=True)

