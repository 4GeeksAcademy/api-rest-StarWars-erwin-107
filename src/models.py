from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

db = SQLAlchemy()

class User(db.Model):
    id = Mapped[int] = mapped_column(primary_key=True)
    email = Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    favorites = db.relationship('Favorite', backref='user', lazy=True)
    def to_dict(self):
        return {
            "id": self.id,
            "email": self.email,
            "favorites":[favorite.to_dict() for favorite in self.favorites]
        }

class People(db.Model):
    id =Mapped[int] = mapped_column(primary_key=True)
    name = Mapped[str] = mapped_column(String(120), nullable=False)
    height = Mapped[str] = mapped_column(String(120))
    mass = Mapped[str] = mapped_column(String(120))

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "height": self.height,
            "mass": self.mass
        }

class Planet(db.Model):
    id = Mapped[int] = mapped_column(primary_key=True)
    name = Mapped[str] = mapped_column(String(120), nullable=False)
    climate = Mapped[str] = mapped_column(String(120))
    population = Mapped[str] = mapped_column(String(120))

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "climate": self.climate,
            "population": self.population
        }

class Favorite(db.Model):
    id = Mapped[int] = mapped_column(primary_key=True)
    user_id = Mapped[int] = mapped_column(ForeignKey('user.id'))
    people_id = Mapped[int] = mapped_column(ForeignKey('people.id'), nullable=False)
    planet_id = Mapped[int] = mapped_column(ForeignKey('planet.id'), nullable=False)
    
    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "people_id": self.people_id,
            "planet_id": self.planet_id
        }
