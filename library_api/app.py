from flask import Flask, request, jsonify, send_file
from flask_sqlalchemy import SQLAlchemy
from flask_restx import Api, Resource, fields
from config import Config

from flask_jwt_extended import (
    JWTManager, create_access_token,
    jwt_required
)

import pandas as pd
import io


# ---------------- APP INIT ---------------- #

app = Flask(__name__)
app.config.from_object(Config)


# ---------------- EXTENSIONS ---------------- #

db = SQLAlchemy(app)

api = Api(
    app,
    title="Library Member API",
    version="1.0",
    description="Flask + PostgreSQL + JWT + Swagger"
)

jwt = JWTManager(app)


# ---------------- DATABASE MODEL ---------------- #

class Member(db.Model):

    __tablename__ = "members"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    phone = db.Column(db.String(20))

    email = db.Column(db.String(100))

    status = db.Column(db.String(50), default="Active")


# ---------------- CREATE TABLES ---------------- #

with app.app_context():
    db.create_all()


# ---------------- SWAGGER MODELS ---------------- #

member_model = api.model("Member", {
    "name": fields.String(required=True),
    "phone": fields.String,
    "email": fields.String,
    "status": fields.String
})


login_model = api.model("Login", {
    "username": fields.String(required=True),
    "password": fields.String(required=True)
})


# ---------------- DUMMY USERS ---------------- #

USERS = {
    "admin": "admin123"
}


# ---------------- LOGIN API ---------------- #

@api.route("/login")
class Login(Resource):

    @api.expect(login_model)
    def post(self):

        data = request.get_json()

        username = data.get("username")
        password = data.get("password")

        if USERS.get(username) == password:

            token = create_access_token(identity=username)

            return {
                "access_token": token
            }, 200

        return {
            "message": "Invalid username or password"
        }, 401


# ---------------- MEMBER CRUD ---------------- #

@api.route("/members")
class MemberList(Resource):

    @jwt_required()
    @api.marshal_list_with(member_model)
    def get(self):

        members = Member.query.all()

        return members


    @jwt_required()
    @api.expect(member_model)
    def post(self):

        data = request.get_json()

        member = Member(
            name=data["name"],
            phone=data.get("phone"),
            email=data.get("email"),
            status=data.get("status", "Active")
        )

        db.session.add(member)
        db.session.commit()

        return {
            "message": "Member added successfully"
        }, 201


@api.route("/members/<int:id>")
class MemberItem(Resource):

    @jwt_required()
    def put(self, id):

        member = Member.query.get_or_404(id)

        data = request.get_json()

        member.name = data.get("name", member.name)
        member.phone = data.get("phone", member.phone)
        member.email = data.get("email", member.email)
        member.status = data.get("status", member.status)

        db.session.commit()

        return {
            "message": "Member updated"
        }


    @jwt_required()
    def delete(self, id):

        member = Member.query.get_or_404(id)

        db.session.delete(member)
        db.session.commit()

        return {
            "message": "Member deleted"
        }


# ---------------- EXPORT TO EXCEL ---------------- #

@api.route("/export")
class ExportExcel(Resource):

    @jwt_required()
    def get(self):

        members = Member.query.all()

        data = []

        for m in members:

            data.append({
                "ID": m.id,
                "Name": m.name,
                "Phone": m.phone,
                "Email": m.email,
                "Status": m.status
            })


        df = pd.DataFrame(data)

        file = io.BytesIO()

        df.to_excel(file, index=False, engine="openpyxl")

        file.seek(0)

        return send_file(
            file,
            download_name="members.xlsx",
            as_attachment=True
        )


# ---------------- RUN SERVER ---------------- #

if __name__ == "__main__":

    app.run(debug=True)
