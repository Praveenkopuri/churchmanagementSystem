
from database.db_connection import get_connection


def register_family(family_name, phone, address):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO families (family_name, phone, address)
        VALUES (?, ?, ?)
    """, (family_name, phone, address))

    conn.commit()

    family_id = cursor.lastrowid

    conn.close()

    return family_id
def get_all_families():

    conn = get_connection()
    cursor = conn.cursor()

    # Write your SQL query here
    cursor.execute("""select * from families""")

    # Fetch all records
    families = cursor.fetchall()
    conn.close()
    return families
def get_family_by_id(family_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""select * from families where family_id = (?)""",(family_id,))
    family = cursor.fetchone()
    conn.close()
    return family
def update_family_address(family_id,new_address):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""update families set address = ? where family_id = ?""",(new_address,family_id))
    conn.commit()
    conn.close()

def update_family_phone(family_id,phone):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""update families set phone = ? where family_id = ?""",(phone,family_id))
    conn.commit()
    conn.close()