import os
import tempfile

# Use a throwaway database; must be set before the app is imported.
_db_dir = tempfile.mkdtemp()
os.environ['DATABASE_URL'] = 'sqlite:///' + os.path.join(_db_dir, 'test.db')
os.environ['ADMIN_PASSWORD'] = 'admin-test-pw'

import pytest
from datetime import datetime, timedelta

from wsgi import app as flask_app, init_db_if_empty
from app import db

flask_app.config['WTF_CSRF_ENABLED'] = False
from app.models import User, ParkingSpot, ParkingSession


@pytest.fixture(autouse=True)
def fresh_db():
    with flask_app.app_context():
        db.drop_all()
        db.create_all()
    init_db_if_empty()
    yield


@pytest.fixture
def app():
    return flask_app


def make_user(username, vehicle_type='Car', role='user', password='pw'):
    with flask_app.app_context():
        u = User(username=username, email=f'{username}@example.com', employee_id=username,
                 vehicle_type=vehicle_type, role=role)
        u.set_password(password)
        db.session.add(u)
        db.session.commit()
        return u.id


def login(username, password='pw'):
    c = flask_app.test_client()
    c.post('/auth/login', data={'username': username, 'password': password})
    return c


def spot_id(number):
    with flask_app.app_context():
        return ParkingSpot.query.filter_by(spot_number=number).first().id


def spot_status(number):
    with flask_app.app_context():
        return ParkingSpot.query.filter_by(spot_number=number).first().status
