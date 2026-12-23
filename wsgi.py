from app import create_app, db
from app.models import User, ParkingSpot
import os

app = create_app()

def init_db_if_empty():
    """Create missing tables, then seed the admin and car spots on first run."""
    with app.app_context():
        db.create_all()

        if not User.query.first():
            admin = User(username='bhavesh', email='admin@parkspot.com', role='admin',
                         first_name='Bhavesh', last_name='Sukhani')
            admin.set_password(os.environ.get('ADMIN_PASSWORD', 'admin123'))
            db.session.add(admin)

        # Make sure every spot exists (adds missing bike spots to older databases too)
        existing = {n for (n,) in db.session.query(ParkingSpot.spot_number).all()}
        for floor in range(1, 4):
            for section, spot_type, count in (('A', '4W', 10), ('B', '4W', 10), ('C', '2W', 15), ('D', '2W', 15)):
                for i in range(1, count + 1):
                    number = f'L{floor}-{section}{i:02d}'
                    if number not in existing:
                        db.session.add(ParkingSpot(spot_number=number, spot_type=spot_type, floor=floor))

        db.session.commit()


init_db_if_empty()

@app.shell_context_processor
def make_shell_context():
    return {'db': db, 'User': User, 'ParkingSpot': ParkingSpot}

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8000))
    debug = os.environ.get('FLASK_DEBUG') == '1'   # auto-reload on save (set by run.ps1)
    # In debug mode only listen on this computer (the debugger must not be reachable from the network)
    app.run(host='127.0.0.1' if debug else '0.0.0.0', port=port, debug=debug)
