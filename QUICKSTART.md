# Quick Start Guide

## Installation

1. **Install Python** (if not already installed)
   - Download from https://www.python.org/downloads/
   - Ensure Python 3.7+ is installed

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Setup Demo Data** (Optional)
   ```bash
   python setup_demo.py
   ```
   This creates sample doctors, patients, and staff for testing.

## Running the Application

```bash
python hospitalmanagment.py
```

## First Time Usage

### Login as Admin
1. Select option `1` for Admin Login
2. Enter password: `hospital123`
3. Navigate through:
   - Doctor Management (create, view, search, update, delete)
   - Staff Management (create, view, search, update, delete)
   - Analytics (view statistics)

### Login as Reception
1. Select option `2` for Reception Login
2. Enter password: `staff123`
3. Options available:
   - Register new patients
   - Search existing patients
   - Find doctors for patients

## Common Tasks

### Register a New Doctor
1. Login as Admin
2. Select "1. Doctor Management"
3. Select "2. Register new doctor"
4. Fill in the required details
5. Doctor ID is auto-generated (e.g., D001, D002)

### Register a New Patient
1. Login as Reception
2. Select "1. New Patient"
3. Fill in patient details
4. Search for a doctor by department or name

### Search for Records
- All search operations are case-insensitive
- You can search by any field (ID, Name, Age, Gender, etc.)

### Update Records
1. Navigate to the respective management menu
2. Select the update option
3. Enter the ID of the record to update
4. Choose which field(s) to update

### View Analytics
1. Login as Admin
2. Select "3. Analytics"
3. View:
   - Total number of doctors
   - Doctors grouped by department
   - Total number of staff

## Tips

- All IDs are auto-generated (D001, P001, S001 format)
- Phone numbers must be exactly 10 digits
- Gender must be M or F
- Age must be between 1 and 129
- CSV files are created automatically when needed
- Data is stored in CSV files in the same directory

## Troubleshooting

### "Module not found: tabulate"
Run: `pip install -r requirements.txt`

### Permission Denied Errors
Ensure you have write permissions in the directory

### Data Not Saving
Check that CSV files are not open in another program

## Security Note

The default passwords are for demonstration only. For production use:
1. Change passwords in `config.ini`
2. Use environment variables
3. Implement proper authentication system
4. Hash passwords instead of storing in plain text

## File Structure

```
HospitalManagement/
├── hospitalmanagment.py    # Main application
├── setup_demo.py           # Demo data generator
├── requirements.txt        # Python dependencies
├── config.ini             # Configuration file
├── README.md              # Full documentation
├── QUICKSTART.md          # This file
├── doctorDetails.csv      # Doctor records (auto-created)
├── patientDetails.csv     # Patient records (auto-created)
└── staffDetails.csv       # Staff records (auto-created)
```

## Need Help?

- Read the full documentation in README.md
- Check the code comments for detailed function descriptions
- Open an issue on GitHub for bugs or feature requests
