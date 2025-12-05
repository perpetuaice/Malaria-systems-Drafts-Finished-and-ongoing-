from app import create_app, db
app = create_app()
with app.app_context():
    db.create_all()
    print('Initialized DB at app/malariashield.db')
