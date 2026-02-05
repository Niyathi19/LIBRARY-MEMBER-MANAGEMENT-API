from flask_sqlalchemy import SQLAlchemy
from datetime import date

db = SQLAlchemy()


class Member(db.Model):

    __tablename__ = "members"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(15))
    email = db.Column(db.String(100))

    join_date = db.Column(db.Date, default=date.today)

    status = db.Column(db.String(20), default="active")
    

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "join_date": str(self.join_date),
            "status": self.status
        }
