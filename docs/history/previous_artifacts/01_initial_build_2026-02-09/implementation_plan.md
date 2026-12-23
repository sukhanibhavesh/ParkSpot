# Parking Spot Locator Implementation Plan

## Goal Description
Transform the application into a "Parking Spot Locator" for a micro-community. The system will track 60 car spots (C-Series) and 110 bike spots (T-Series) with distinct User and Admin dashboards.

## Proposed Changes

### 1. Data & Models
#### [MODIFY] [seed_data.py](file:///C:/Users/BhaveshS/.gemini/antigravity/scratch/parking_digital_twin/seed_data.py)
-   **Car Spots (60)**: Naming convention `C-A01` to `C-F10` (6 Rows/Sections of 10).
-   **Bike Spots (110)**: Naming convention `T-001` to `T-110`.
-   **Users**: Ensure 60 dummy employees exist.

### 2. Screen 1: Home/Spot Map (User & Admin)
#### [MODIFY] [index.html](file:///C:/Users/BhaveshS/.gemini/antigravity/scratch/parking_digital_twin/app/templates/index.html)
-   **Search Bar**: Find vehicle by License Plate or Employee ID.
-   **Visual Grid**:
    -   Display C-Series in one section (6 rows).
    -   Display T-Series in another section.
-   **Color Coding**:
    -   **User**: Green (Free), Blue (My Spot).
    -   **Admin**: Green (Free), Red (Occupied), Yellow (Blocked).

### 3. Screen 2: User Dashboard
#### [NEW] [user_dashboard.html](file:///C:/Users/BhaveshS/.gemini/antigravity/scratch/parking_digital_twin/app/templates/user_dashboard.html)
-   **My Vehicle**: Plate Number & Type.
-   **Live Status**: Current Spot ID & Start Time (if parked). "Locate My Car" button (links to map with highlight).
-   **History**: Table of last 5 sessions.
-   *Note: This might be integrated into `index.html` as a "My Dashboard" tab or separate route.*

### 4. Screen 3: Admin Management Panel
#### [MODIFY] [admin.html](file:///C:/Users/BhaveshS/.gemini/antigravity/scratch/parking_digital_twin/app/templates/admin.html)
-   **Metrics**: 4 Large Cards (Total Cars, Avail Cars, Total Bikes, Avail Bikes).
-   **Spot Override**: Form input for Spot ID -> toggle status (Blocked/Free).
-   **Occupancy List**: DataTable of occupied spots (Spot, Plate, User, Time).

### 5. Backend Logic
#### [MODIFY] [routes.py](file:///C:/Users/BhaveshS/.gemini/antigravity/scratch/parking_digital_twin/app/main/routes.py)
-   Update `index` to handle search queries.
-   Add logic for "My History".
-   Update Admin stats calculation for specific Car/Bike counts.

## Verification Plan
### Automated Tests
-   **verify_community.py**: Test for existence of specific spot IDs (C-A01, T-100).
-   Test Admin Override function.
-   Test User History retrieval.

### Manual Verification
-   **Map**: Check grid layout and color coding.
-   **Search**: Try searching for a dummy user's plate.
-   **Admin**: Block a spot via the override form and check if it turns Yellow on map.

# Enhancements Phase 2: ParkSpot Branding & Advanced Admin
## UI/UX
- [ ] **Login Page**:
    - [ ] Rename to "ParkSpot", remove "Micro-Community".
    - [ ] Set background wallpaper (generate image).
- [ ] **Sidebar**: Completely hide on Login/Register pages.

## Admin Features
- [ ] **Bulk Updates**: Allow selecting multiple spots to Block/Free.
- [ ] **Manual Assignment**: Allow Admin to assign a specific user to a spot.

## Backend
- [ ] **Routes**: Add `admin_bulk_update` and `admin_assign_spot` endpoints.

# Enhancements Phase 3: Visual Floor Plan Map
## UI/UX
- [ ] **Multi-Floor Navigation**: Add tabs (Floor 1, 2, 3) to the Home screen.
- [ ] **Map Layout**:
    - [ ] Create a "Map-view" container with a central driveway.
    - [ ] Add "ENTRANCE" and "EXIT" labels.
    - [ ] Separate Car and Bike zones visually on the map.
    - [ ] Add architectural markers (pillars, paths).
- [ ] **Mobile Optimization**: Ensure the map remains readable on smaller screens.

## Backend
- [x] **Backend**: Update `index` to support `floor` query parameter and filter spots by floor.

# Enhancements Phase 4: Premium Map Layout & Occupancy Details
## UI/UX
- [ ] **Granular Layout (Match Reference)**:
    - [ ] **Car Zone**: 4 Sections (A, B, C, D) with 5 spots each in a vertical column.
    - [ ] **Bike Zone**: 4 Sections (A, B, C, D) with grouped horizontal rows.
    - [ ] **Central Divider**: Styled "TRANSITION ZONE" divider.
    - [ ] **Entrance/Exit**: Styled buttons at the very top and bottom.
- [ ] **Spot Detail Modal**:
    - [ ] Implement a rich "Spot Details" modal triggered by click.
    - [ ] Show Full ID, Level, Status, Type, License Plate, EMP ID, and Time.
    - [ ] Add "Block" (Admin only) and "Close" actions.
- [ ] **Hover Effects**: Add subtle hover scaling and detail highlights.

## Data & Seeding
- [ ] **Onboarding**: Add 20 additional dummy users (Total 80).
- [ ] **Initial Occupancy**: Update `seed_data.py` to randomly occupy ~40% of spots upon seeding.

## Backend
- [ ] **Optimization**: Ensure `index` route efficiently joins `User` and `ParkingSession` for modal data.
