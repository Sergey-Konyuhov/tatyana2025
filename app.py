import os
from flask import Flask, current_app
from flask_mysqldb import MySQL
from auth.route import user_bp, select_bp, api_bp
app = Flask(__name__)
mysql = MySQL(app)

app.config['MYSQL_USER'] = 'tzrvuuwwta'#'root'
app.config['MYSQL_PASSWORD'] = 'SUjw6SO$av8cq4Eh'
app.config['MYSQL_HOST'] = 'test-fl-server2-server.mysql.database.azure.com'#'localhost'
app.config['MYSQL_DB'] = 'bookingplatform'

app.config['MYSQL_SSL_DISABLED'] = False

app.mysql = mysql

app.register_blueprint(user_bp)

# lab4
app.register_blueprint(select_bp)

# lab5
app.register_blueprint(api_bp)

if __name__ == '__main__':
    app.run(debug=True)
