from flask import Flask, render_template, request, jsonify
import pymysql

app = Flask(__name__)

# RDS Config
db_config = {
    'host': 'database-1.c5e8egkg6jtm.ap-south-1.rds.amazonaws.com',
    'user': 'maa',
    'password': 'Ravikkksss',
    'database': 'bloodbank',
    'cursorclass': pymysql.cursors.DictCursor
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/add-donor', methods=['POST'])
def add_donor():
    try:
        data = request.json
        db = pymysql.connect(**db_config)
        with db.cursor() as cursor:
            sql = "INSERT INTO donors (name, mobile, city, blood_group) VALUES (%s, %s, %s, %s)"
            cursor.execute(sql, (data['name'], data['mobile'], data['city'], data['blood_group']))
        db.commit()
        db.close()
        return jsonify({"message": "Success"}), 200
    except Exception as e:
        print(f"Add Donor Error: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/search', methods=['GET'])
def search():
    try:
        city = request.args.get('city')
        blood = request.args.get('blood')
        db = pymysql.connect(**db_config)
        with db.cursor() as cursor:
            # Query to match city and blood group
            sql = "SELECT name, mobile FROM donors WHERE city=%s AND blood_group=%s"
            cursor.execute(sql, (city, blood))
            results = cursor.fetchall()
        db.close()
        return jsonify({"total": len(results), "donors": results}), 200
    except Exception as e:
        print(f"Search Error: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
