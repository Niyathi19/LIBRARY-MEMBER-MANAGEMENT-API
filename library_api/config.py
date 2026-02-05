class Config:

    SQLALCHEMY_DATABASE_URI = "postgresql://postgres:postgres123@localhost:5432/library_db"

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    JWT_SECRET_KEY = "my-secret-key"
