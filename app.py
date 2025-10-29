from flask import Flask
import psycopg2
import yaml
import os

app = Flask(__name__)

# Загружаем конфиг
config_path = os.path.join(os.path.dirname(__file__), 'config.yaml')
with open(config_path, 'r') as f:
    config = yaml.safe_load(f)

db_config = config['database']

@app.route('/')
def index():
    try:
        conn = psycopg2.connect(
            host=db_config['host'],
            port=db_config['port'],
            database=db_config['name'],
            user=db_config['user'],
            password=db_config['password']
        )
        cur = conn.cursor()
        cur.execute("SELECT name, email FROM users;")
        users = cur.fetchall()
        cur.close()
        conn.close()

        html = "<h2>Users from PostgreSQL (via WSL + Docker):</h2><ul>"
        for name, email in users:
            html += f"<li><strong>{name}</strong> — {email}</li>"
        html += "</ul>"
        return html
    except Exception as e:
        return f"<h1>❌ Error connecting to DB:</h1><pre>{str(e)}</pre>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=config['app']['port'])
