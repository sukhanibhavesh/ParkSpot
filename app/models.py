from datetime import datetime
from app import db, login
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), index=True, unique=True)
    email = db.Column(db.String(120), index=True, unique=True)
    password_hash = db.Column(db.String(128))
    role = db.Column(db.String(20), default='user') # 'admin' or 'user'
    license_plate = db.Column(db.String(20))
    first_name = db.Column(db.String(64))
    last_name = db.Column(db.String(64))
    employee_id = db.Column(db.String(32), index=True, unique=True)
    phone_number = db.Column(db.String(20))
    address = db.Column(db.String(255))
    status = db.Column(db.String(20), default='active')
    vehicle_type = db.Column(db.String(20)) # 'Car' or 'Bike'
    company = db.Column(db.String(64))
    
    # Relationships
    sessions = db.relationship('ParkingSession', backref='driver', lazy='dynamic')
    notifications = db.relationship('Notification', backref='recipient', lazy='dynamic')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return '<User {}>'.format(self.username)

@login.user_loader
def load_user(id):
    return User.query.get(int(id))

class ParkingSpot(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    spot_number = db.Column(db.String(10), unique=True, nullable=False)
    spot_type = db.Column(db.String(10), nullable=False) # '2W' or '4W'
    floor = db.Column(db.Integer, nullable=False, default=1)
    status = db.Column(db.String(20), default='free') # 'free', 'occupied', 'blocked'
    occupied_by_user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    blocked_at = db.Column(db.DateTime, nullable=True)
    blocked_until = db.Column(db.DateTime, nullable=True)
    
    # Relationships
    occupant = db.relationship('User', foreign_keys=[occupied_by_user_id])

    def __repr__(self):
        return '<ParkingSpot {} ({})>'.format(self.spot_number, self.status)

class ParkingSession(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    spot_id = db.Column(db.Integer, db.ForeignKey('parking_spot.id'), nullable=False)
    start_time = db.Column(db.DateTime, index=True, default=datetime.utcnow)
    planned_end_time = db.Column(db.DateTime, nullable=True)
    end_time = db.Column(db.DateTime, nullable=True)
    status = db.Column(db.String(20), default='active') # 'active', 'completed'
    
    # Relationships
    spot = db.relationship('ParkingSpot', backref='sessions')

    def __repr__(self):
        return '<ParkingSession {}: User {} -> Spot {}>'.format(self.id, self.user_id, self.spot_id)

class Notification(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    recipient_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    message = db.Column(db.String(255), nullable=False)
    timestamp = db.Column(db.DateTime, index=True, default=datetime.utcnow)
    is_read = db.Column(db.Boolean, default=False)

    def __repr__(self):
        return '<Notification {}>'.format(self.message)
