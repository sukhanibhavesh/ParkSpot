from datetime import datetime, timedelta

from app import db
from app.models import ParkingSession, Notification, User, ParkingSpot
from conftest import make_user, login, spot_id, spot_status, flask_app


def admin():
    return login('bhavesh', 'admin-test-pw')


def test_first_run_creates_all_150_spots():
    with flask_app.app_context():
        assert ParkingSpot.query.count() == 150
        assert ParkingSpot.query.filter_by(spot_type='4W').count() == 60
        assert ParkingSpot.query.filter_by(spot_type='2W').count() == 90


def test_pages_require_login():
    c = flask_app.test_client()
    for url in ('/', '/my-parking', '/park-map', '/park-map/data'):
        r = c.get(url)
        assert r.status_code == 302 and '/auth/login' in r.headers['Location']


def test_vehicle_type_is_enforced():
    make_user('carguy', 'Car'); make_user('bikeguy', 'Bike')
    car, bike = login('carguy'), login('bikeguy')
    car.get(f"/park/{spot_id('L1-C01')}")
    bike.get(f"/park/{spot_id('L1-A01')}")
    assert spot_status('L1-C01') == 'free' and spot_status('L1-A01') == 'free'
    car.get(f"/park/{spot_id('L1-A01')}")
    bike.get(f"/park/{spot_id('L1-C01')}")
    assert spot_status('L1-A01') == 'occupied' and spot_status('L1-C01') == 'occupied'


def test_admin_cannot_assign_wrong_vehicle_type():
    make_user('carguy', 'Car')
    r = admin().post(f"/admin/update_status/{spot_id('L1-C03')}",
                     json={'status': 'occupied', 'user_identifier': 'carguy'})
    assert r.status_code == 400


def test_cannot_park_on_a_taken_spot():
    make_user('a'); make_user('b')
    login('a').get(f"/park/{spot_id('L1-A01')}")
    login('b').get(f"/park/{spot_id('L1-A01')}")
    with flask_app.app_context():
        assert ParkingSession.query.filter_by(status='active').count() == 1


def test_moving_a_user_frees_the_old_spot():
    make_user('a')
    login('a').get(f"/park/{spot_id('L1-A01')}")
    admin().post(f"/admin/update_status/{spot_id('L1-A02')}", json={'status': 'occupied', 'user_identifier': 'a'})
    assert spot_status('L1-A01') == 'free' and spot_status('L1-A02') == 'occupied'


def test_deleting_a_user_with_history_works():
    uid = make_user('a')
    login('a').get(f"/park/{spot_id('L1-A01')}")
    assert admin().post(f'/admin/user/delete/{uid}').status_code == 302
    assert spot_status('L1-A01') == 'free'


def _session_for(username):
    with flask_app.app_context():
        u = User.query.filter_by(username=username).first()
        return ParkingSession.query.filter_by(user_id=u.id, end_time=None).first().id


def _set_end(session_id, delta):
    with flask_app.app_context():
        s = db.session.get(ParkingSession, session_id)
        s.planned_end_time = datetime.utcnow() + delta
        db.session.commit()


def test_parking_with_hours_sets_planned_end():
    make_user('a')
    login('a').get(f"/park/{spot_id('L1-A01')}?hours=2")
    with flask_app.app_context():
        s = ParkingSession.query.first()
        assert 1.9 < (s.planned_end_time - datetime.utcnow()).total_seconds() / 3600 < 2.1


def test_reminder_then_auto_release_and_extend():
    make_user('a')
    c = login('a')
    c.get(f"/park/{spot_id('L1-A01')}?hours=1")
    sid = _session_for('a')

    _set_end(sid, timedelta(minutes=5))
    assert b'planned parking time ends' in c.get('/my-parking').data

    c.post('/extend', data={'hours': '1'})
    with flask_app.app_context():
        assert db.session.get(ParkingSession, sid).planned_end_time > datetime.utcnow() + timedelta(minutes=60)

    _set_end(sid, timedelta(minutes=-5))
    assert b'planned parking time ended' in c.get('/my-parking').data
    assert spot_status('L1-A01') == 'occupied'

    _set_end(sid, timedelta(minutes=-40))
    c.get('/park-map/data')
    assert spot_status('L1-A01') == 'free'
    with flask_app.app_context():
        assert db.session.get(ParkingSession, sid).status == 'completed'
        assert Notification.query.filter(Notification.message.like('%auto-released%')).count() >= 1


def test_park_map_data_lists_all_spots():
    make_user('a')
    r = login('a').get('/park-map/data')
    assert r.status_code == 200 and len(r.get_json()) == 150
