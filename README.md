# Hospital Management System

A comprehensive hospital database management system built with Python. This system manages doctors, staff, and patient records with role-based access control.

## Features

### Admin Features
- **Doctor Management**
  - Register new doctors with auto-generated IDs
  - View all doctors with formatted tables
  - Search doctors by any field
  - Update doctor information
  - Delete doctor records
  
- **Staff Management**
  - Register new staff members
  - View all staff with formatted tables
  - Search staff by any field
  - Update staff information
  - Delete staff records

- **Analytics Dashboard**
  - View total number of doctors
  - View doctors grouped by department
  - View total number of staff members

### Reception Features
- **New Patient Registration**
  - Register new patients with auto-generated IDs
  - Search for doctors by department or name
  - Display available doctors in formatted tables

- **Existing Patient Management**
  - Lookup existing patients by ID
  - Update patient information
  - Search for doctors for treatment

## Installation

### Prerequisites
- Python 3.7 or higher

### Setup Instructions

1. Clone the repository:
```bash
git clone https://github.com/codingwithnsh/HospitalManagement.git
cd HospitalManagement
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the application:
```bash
python hospitalmanagment.py
```

### Login Credentials

**Admin Login:**
- Password: `hospital123`

**Reception Login:**
- Password: `staff123`

> ⚠️ **Security Note**: These are default passwords for demonstration. In production, use environment variables or secure configuration files.

## System Structure

### Data Files
The system uses CSV files for data storage:
- `doctorDetails.csv` - Stores doctor information
- `patientDetails.csv` - Stores patient records
- `staffDetails.csv` - Stores staff information

Files are automatically created with proper headers when first accessed.

### Data Models

**Doctor Record:**
- DoctorID (Auto-generated: D001, D002, ...)
- Name
- Age
- Gender (M/F)
- Department
- Post
- Phone (10 digits)

**Patient Record:**
- PatientID (Auto-generated: P001, P002, ...)
- Name
- Age
- Gender (M/F)
- Problems (Medical conditions)
- Phone (10 digits)

**Staff Record:**
- StaffID (Auto-generated: S001, S002, ...)
- Name
- Age
- Gender (M/F)
- WorkType
- Phone (10 digits)

## Features in Detail

### Input Validation
- Names cannot be empty
- Age must be between 1 and 129
- Gender must be M or F
- Phone numbers must be exactly 10 digits
- All fields are validated before saving

### Auto-ID Generation
- Each entity (Doctor, Patient, Staff) gets a unique auto-incremented ID
- IDs are formatted with prefix and zero-padded numbers (e.g., D001, P025, S010)

### Search Functionality
- Search any record by any field
- Case-insensitive search
- Results displayed in formatted tables

### Data Display
- All records displayed using tabulate library
- Clean, formatted table output with grid borders
- Index numbers for easy reference

## Development

### Code Structure
- `ensureheader()` - Ensures CSV files have correct headers
- `makeId()` - Generates unique IDs for records
- `validate*()` - Various validation functions
- `get*Details()` - Functions to collect user input
- `addRow()`, `updateRecord()`, `deleteRecord()` - CRUD operations
- `showAll()`, `searchByField()` - Display and search functions

### Future Enhancements
- [ ] Implement database backend (SQLite/PostgreSQL)
- [ ] Add appointment scheduling system
- [ ] Implement billing and payment tracking
- [ ] Add email notifications
- [ ] Create web-based interface
- [ ] Add user authentication with hashed passwords
- [ ] Implement backup and restore functionality
- [ ] Add medical history tracking
- [ ] Generate reports and statistics
- [ ] Add prescription management

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available for educational purposes.

## Author

Created by Swapnil (codingwithnsh)

## Support

For issues, questions, or contributions, please open an issue on GitHub.