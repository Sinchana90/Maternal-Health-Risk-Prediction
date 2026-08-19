import sqlite3, config

conn = sqlite3.connect(config.DB_PATH)
c = conn.cursor()
c.execute('DELETE FROM health_data')
c.execute('DELETE FROM appointments')
c.execute('DELETE FROM doctor_clinics')
c.execute('DELETE FROM clinics')
c.execute("DELETE FROM users WHERE role != 'admin'")
conn.commit()
conn.close()
print('Database cleared.')
