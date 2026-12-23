import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # repo root

from app import create_app, db
from app.models import ParkingSpot, User, ParkingSession
import random
from datetime import datetime

app = create_app()

def seed_data():
    with app.app_context():
        # Drop and recreate tables to apply schema changes
        print("Dropping and recreating all tables...")
        db.drop_all()
        db.create_all()
        
        # --- Seed Spots ---
        spots = []
        
        # 3 Floors
        for floor in range(1, 4):
            # Car Spots: Section A (10) and B (10) = 20 per floor
            for section in ['A', 'B']:
                for i in range(1, 11):
                    spot_num = f'L{floor}-{section}{i:02d}' # e.g., L1-A01
                    spots.append(ParkingSpot(spot_number=spot_num, spot_type='4W', floor=floor))
            
            # Bike Spots: Section C (15) and D (15) = 30 per floor
            for section in ['C', 'D']:
                for i in range(1, 16):
                    spot_num = f'L{floor}-{section}{i:02d}' # e.g., L1-C01
                    spots.append(ParkingSpot(spot_number=spot_num, spot_type='2W', floor=floor))
            
        db.session.add_all(spots)
        print(f"Seeded {len(spots)} parking spots (60 Cars, 90 Bikes).")
        
        # --- Seed Users ---
        users = []
        # Create Admin
        admin = User(
            username='admin', 
            email='admin@parking.com', 
            role='admin', 
            license_plate='ADMIN01',
            first_name='System',
            last_name='Administrator',
            employee_id='ADMIN001',
            phone_number='000-000-0000'
        )
        admin.set_password('admin123')
        users.append(admin)
        
        # Create 80 Dummy Employees (60 + 20 new)
        first_names = ['Aarav', 'Vivaan', 'Aditya', 'Vihaan', 'Arjun', 'Sai', 'Reyansh', 'Ayan', 'Krishna', 'Ishaan',
                       'Diya', 'Saanvi', 'Ananya', 'Aadhya', 'Pari', 'Anika', 'Navya', 'Myra', 'Riya', 'Aarvi',
                       'Kabir', 'Ishani', 'Advait', 'Kavya', 'Rohan', 'Sanya', 'Aryan', 'Isha', 'Dev', 'Zoya']
        last_names = ['Sharma', 'Verma', 'Gupta', 'Malhotra', 'Bhatia', 'Saxena', 'Mehta', 'Chopra', 'Singh', 'Patel',
                      'Kulkarni', 'Deshmukh', 'Joshi', 'Rao', 'Iyer', 'Menon', 'Nair', 'Reddy', 'Pillai', 'Goud']
        
        for i in range(1, 81):
            fname = random.choice(first_names)
            lname = random.choice(last_names)
            username = f'emp{i:03d}'
            email = f'{username}@project-parkspot.com'
            plate = f'MH{random.randint(10, 99)}{random.choice(["AB", "CD", "EF", "GH", "JK"])}{random.randint(1000, 9999)}'
            
            u = User(
                username=username, 
                email=email, 
                role='user', 
                vehicle_type='Car' if i <= 32 else 'Bike',
                license_plate=plate,
                first_name=fname,
                last_name=lname,
                employee_id=f'EMP{i:03d}',
                phone_number=f'{random.randint(700, 999)}-{random.randint(100, 999)}-{random.randint(1000, 9999)}'
            )
            u.set_password('password123')
            users.append(u)
            
        db.session.add_all(users)
        db.session.commit()
        print(f"Seeded {len(users)} users.")

        # --- Random Occupancy (approx 40% of car spots and 40% of bike spots) ---
        # Users only get a spot that matches their vehicle type.
        occupied_count = 0
        for vehicle, spot_type in (('Car', '4W'), ('Bike', '2W')):
            type_users = User.query.filter_by(role='user', vehicle_type=vehicle).all()
            type_spots = ParkingSpot.query.filter_by(spot_type=spot_type).all()
            random.shuffle(type_users)
            chosen = random.sample(type_spots, int(len(type_spots) * 0.4))
            for spot, user in zip(chosen, type_users):
                spot.status = 'occupied'
                spot.occupied_by_user_id = user.id
                db.session.add(ParkingSession(user_id=user.id, spot_id=spot.id,
                                              start_time=datetime.utcnow(), status='active'))
                occupied_count += 1
        num_to_occupy = occupied_count

        db.session.commit()
        print(f"Initialized random occupancy for {num_to_occupy} spots.")

if __name__ == '__main__':
    seed_data()
