from flask import Flask, request, jsonify
import psycopg2

app = Flask(__name__)

# PostgreSQL connection details
DB_HOST = "localhost"
DB_NAME = "taskdb"
DB_USER = "postgres"
DB_PASS = "harshit"
DB_PORT = "5432"

def get_db_connection():
    conn = psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASS,
        port=DB_PORT
    )
    return conn

# GET all users
@app.route('/users', methods=['GET'])
def get_users():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT * FROM users;')
    rows = cur.fetchall()
    cur.close()
    conn.close()

    users = []
    for row in rows:
        users.append({
            'user_id': row[0],
            'first_name': row[1],
            'last_name': row[2],
            'email': row[3],
            'phone_number': row[4],
            'address': row[5]
        })
    return jsonify(users)

# POST add a new user
@app.route('/users', methods=['POST'])
def add_user():
    data = request.get_json()

    user_id = data['user_id']
    first_name = data['first_name']
    last_name = data['last_name']
    email = data['email']
    phone_number = data['phone_number']
    address = data['address']

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        '''
        INSERT INTO users (user_id, first_name, last_name, email, phone_number, address)
        VALUES (%s, %s, %s, %s, %s, %s);
        ''',
        (user_id, first_name, last_name, email, phone_number, address)
    )
    conn.commit()
    cur.close()
    conn.close()

    return jsonify({'message': 'User added successfully!'})

# DELETE a user by user_id
@app.route('/users/<string:user_id>', methods=['DELETE'])
def delete_user(user_id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('DELETE FROM users WHERE user_id = %s;', (user_id,))
    conn.commit()
    cur.close()
    conn.close()

    return jsonify({'message': 'User deleted successfully!'})

if __name__ == '__main__':
    app.run(debug=True)
