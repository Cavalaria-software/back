# cavalaria/config/__init__.py

import pymysql

# Força o Django a usar o PyMySQL como driver do MySQL
pymysql.install_as_MySQLdb()