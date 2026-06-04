from app.database.hana_connection import get_hana_connection

try:

    conn = get_hana_connection()

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM RAG_FOLDERS")

    rows = cursor.fetchall()

    print(rows)

    conn.close()

except Exception as e:
    print("ERROR:", e)