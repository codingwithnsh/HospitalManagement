#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Setup script for Hospital Management System
Creates sample data for testing and demonstration purposes
"""

import csv
import os

# File paths
doctorFile = 'doctorDetails.csv'
patientFile = 'patientDetails.csv'
staffFile = 'staffDetails.csv'

# Headers
doctorHeader = ['DoctorID', 'Name', 'Age', 'Gender', 'Department', 'Post', 'Phone']
patientHeader = ['PatientID', 'Name', 'Age', 'Gender', 'Problems', 'Phone']
staffHeader = ['StaffID', 'Name', 'Age', 'Gender', 'WorkType', 'Phone']

# Sample data
sample_doctors = [
    ['D001', 'Dr. Sarah Johnson', '45', 'F', 'Cardiology', 'Senior Consultant', '9876543210'],
    ['D002', 'Dr. Michael Chen', '38', 'M', 'Neurology', 'Consultant', '9876543211'],
    ['D003', 'Dr. Emily Wilson', '42', 'F', 'Pediatrics', 'Senior Consultant', '9876543212'],
    ['D004', 'Dr. James Brown', '50', 'M', 'Orthopedics', 'Head of Department', '9876543213'],
    ['D005', 'Dr. Lisa Anderson', '36', 'F', 'Dermatology', 'Consultant', '9876543214'],
]

sample_patients = [
    ['P001', 'John Smith', '35', 'M', 'Chest Pain', '8765432109'],
    ['P002', 'Mary Jones', '28', 'F', 'Migraine', '8765432108'],
    ['P003', 'Robert Taylor', '42', 'M', 'Back Pain', '8765432107'],
    ['P004', 'Jennifer Davis', '8', 'F', 'Fever', '8765432106'],
    ['P005', 'William Wilson', '65', 'M', 'Skin Rash', '8765432105'],
]

sample_staff = [
    ['S001', 'Alice Cooper', '30', 'F', 'Receptionist', '7654321098'],
    ['S002', 'Bob Martin', '35', 'M', 'Nurse', '7654321097'],
    ['S003', 'Carol White', '28', 'F', 'Lab Technician', '7654321096'],
    ['S004', 'David Lee', '40', 'M', 'Pharmacist', '7654321095'],
    ['S005', 'Emma Green', '32', 'F', 'Nurse', '7654321094'],
]

def create_sample_data():
    """Create sample CSV files with demo data"""
    print("=" * 60)
    print("Hospital Management System - Setup Script")
    print("=" * 60)
    
    # Check if files already exist
    files_exist = any(os.path.exists(f) for f in [doctorFile, patientFile, staffFile])
    
    if files_exist:
        response = input("\nWarning: Data files already exist. Overwrite? (y/n): ").lower()
        if response != 'y':
            print("Setup cancelled. Existing data preserved.")
            return
    
    # Create doctor file
    print("\nCreating doctor records...")
    with open(doctorFile, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(doctorHeader)
        writer.writerows(sample_doctors)
    print(f"✓ Created {doctorFile} with {len(sample_doctors)} doctors")
    
    # Create patient file
    print("Creating patient records...")
    with open(patientFile, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(patientHeader)
        writer.writerows(sample_patients)
    print(f"✓ Created {patientFile} with {len(sample_patients)} patients")
    
    # Create staff file
    print("Creating staff records...")
    with open(staffFile, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(staffHeader)
        writer.writerows(sample_staff)
    print(f"✓ Created {staffFile} with {len(sample_staff)} staff members")
    
    print("\n" + "=" * 60)
    print("Setup completed successfully!")
    print("=" * 60)
    print("\nYou can now run the main application:")
    print("  python hospitalmanagment.py")
    print("\nLogin Credentials:")
    print("  Admin Password: hospital123")
    print("  Reception Password: staff123")
    print("=" * 60)

if __name__ == "__main__":
    try:
        create_sample_data()
    except Exception as e:
        print(f"\nError during setup: {e}")
        print("Please ensure you have write permissions in this directory.")
