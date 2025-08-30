# imports igual que antes
import os
from flask import Flask, request, jsonify
from flask_migrate import Migrate
from flask_swagger import swagger
from flask_cors import CORS
from utils import APIException, generate_sitemap
from admin import setup_admin
from models import db, User, People, Planet, Favorite

app = Flask(__name__)
app.url_map.strict_slashes = False

# Config DB
db_url = os.getenv("DATABASE_URL")
if db_url is not None:
    app.config['SQLALCHEMY_DATABASE_URI'] = db_url.replace("postgres://", "postgresql://")
else:
    app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:////tmp/test.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

MIGRATE = Migrate(app, db)
db.init_app(app)
CORS(app)
setup_admin(app)

# Error handler
@app.errorhandler(APIException)
def handle_invalid_usage(error):
    return jsonify(error.to_dict()), error.status_code

@app.route('/')
def sitemap():
    return generate_sitemap(app)

# GET /people
@app.route('/people', methods=['GET'])
def get_all_people():
    people = People.query.all()
    result = [person.to_dict() for person in people]
    return jsonify(result), 200

# GET /people/<id>
@app.route('/people/<int:people_id>', methods=['GET'])
def get_person_by_id(people_id):
    person = People.query.get(people_id)
    if person:
        return jsonify(person.to_dict()), 200
    return jsonify({"error": "Personaje no encontrado"}), 404

# GET /planet
@app.route('/planet', methods=['GET'])
def get_all_planets():
    planets = Planet.query.all()
    result = [planet.to_dict() for planet in planets]
    return jsonify(result), 200

# GET /planet/<id>
@app.route('/planet/<int:planet_id>', methods=['GET'])
def get_planet_by_id(planet_id):
    planet = Planet.query.get(planet_id)
    if planet:
        return jsonify(planet.to_dict()), 200
    return jsonify({"error": "Planeta no encontrado"}), 404

# GET /user
@app.route('/user', methods=['GET'])
def get_all_users():
    users = User.query.all()
    result = [user.to_dict() for user in users]
    return jsonify(result), 200

# GET /user/<id>
@app.route('/user/<int:user_id>', methods=['GET'])
def get_user_by_id(user_id):
    user = User.query.get(user_id)
    if user:
        return jsonify(user.to_dict()), 200
    return jsonify({"error": "Usuario no encontrado"}), 404

# GET /user/favorite
@app.route('/user/favorite', methods=['GET'])
def get_user_favorite():
    user_id = 1  # Simulando usuario logueado
    favorites = Favorite.query.filter_by(user_id=user_id).all()
    result = [fav.to_dict() for fav in favorites]
    return jsonify(result), 200

# POST /favorite/planet/<planet_id>
@app.route('/favorite/planet/<int:planet_id>', methods=['POST'])
def add_favorite_planet(planet_id):
    user_id = 1
    planet = Planet.query.get(planet_id)
    if not planet:
        return jsonify({"error": "Planeta no encontrado"}), 404

    already = Favorite.query.filter_by(user_id=user_id, planet_id=planet_id).first()
    if already:
        return jsonify({"error": "Ya está en favoritos"}), 400

    new_fav = Favorite(user_id=user_id, planet_id=planet_id)
    db.session.add(new_fav)
    db.session.commit()
    return jsonify({"msg": "Planeta agregado a favoritos"}), 201

# POST /favorite/people/<people_id>
@app.route('/favorite/people/<int:people_id>', methods=['POST'])
def add_favorite_people(people_id):
    user_id = 1
    person = People.query.get(people_id)
    if not person:
        return jsonify({"error": "Personaje no encontrado"}), 404

    already = Favorite.query.filter_by(user_id=user_id, people_id=people_id).first()
    if already:
        return jsonify({"error": "Ya está en favoritos"}), 400

    new_fav = Favorite(user_id=user_id, people_id=people_id)
    db.session.add(new_fav)
    db.session.commit()
    return jsonify({"msg": "Personaje agregado a favoritos"}), 201

# DELETE /favorite/planet/<planet_id>
@app.route('/favorite/planet/<int:planet_id>', methods=['DELETE'])
def delete_favorite_planet(planet_id):
    user_id = 1
    favorite = Favorite.query.filter_by(user_id=user_id, planet_id=planet_id).first()

    if not favorite:
        return jsonify({"error": "Planeta no está en favoritos"}), 404

    db.session.delete(favorite)
    db.session.commit()
    return jsonify({"msg": "Planeta eliminado de favoritos"}), 200

# DELETE /favorite/people/<people_id>
@app.route('/favorite/people/<int:people_id>', methods=['DELETE'])
def delete_favorite_people(people_id):
    user_id = 1
    favorite = Favorite.query.filter_by(user_id=user_id, people_id=people_id).first()

    if not favorite:
        return jsonify({"error": "Personaje no está en favoritos"}), 404

    db.session.delete(favorite)
    db.session.commit()
    return jsonify({"msg": "Personaje eliminado de favoritos"}), 200

# Main
if __name__ == '__main__':
    PORT = int(os.environ.get('PORT', 3000))
    app.run(host='0.0.0.0', port=PORT, debug=True)
