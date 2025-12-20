#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test script for Hospital Management System
Validates core functionality without user interaction
"""

import csv
import os
import sys
import tempfile
import shutil

# Import functions from main module
sys.path.insert(0, os.path.dirname(__file__))

def test_csv_creation():
    """Test CSV file creation and header validation"""
    print("Testing CSV file creation...")
    
    # Import after path is set
    import hospitalmanagment as hm
    
    # Ensure files exist
    hm.ensureheader(hm.doctorFile, hm.doctorHeader)
    hm.ensureheader(hm.patientFile, hm.patientHeader)
    hm.ensureheader(hm.staffFile, hm.staffHeader)
    
    # Verify headers
    with open(hm.doctorFile, 'r') as f:
        header = next(csv.reader(f))
        assert header == hm.doctorHeader, "Doctor header mismatch"
    
    with open(hm.patientFile, 'r') as f:
        header = next(csv.reader(f))
        assert header == hm.patientHeader, "Patient header mismatch"
    
    with open(hm.staffFile, 'r') as f:
        header = next(csv.reader(f))
        assert header == hm.staffHeader, "Staff header mismatch"
    
    print("✓ CSV file creation and headers validated")

def test_id_generation():
    """Test auto-ID generation"""
    print("Testing ID generation...")
    
    import hospitalmanagment as hm
    
    # Test doctor ID generation
    doc_id1 = hm.makeId(hm.doctorFile, "D", "DoctorID")
    assert doc_id1.startswith("D"), "Doctor ID should start with D"
    assert doc_id1[1:].isdigit(), "Doctor ID should have numeric part"
    
    # Test patient ID generation
    pat_id1 = hm.makeId(hm.patientFile, "P", "PatientID")
    assert pat_id1.startswith("P"), "Patient ID should start with P"
    
    # Test staff ID generation
    staff_id1 = hm.makeId(hm.staffFile, "S", "StaffID")
    assert staff_id1.startswith("S"), "Staff ID should start with S"
    
    print(f"✓ ID generation works correctly: {doc_id1}, {pat_id1}, {staff_id1}")

def test_validation_functions():
    """Test input validation functions"""
    print("Testing validation functions...")
    
    import hospitalmanagment as hm
    
    # Test phone validation
    assert hm.validatePhone("1234567890") == True, "Valid phone should pass"
    assert hm.validatePhone("123") == False, "Short phone should fail"
    assert hm.validatePhone("abcdefghij") == False, "Non-numeric phone should fail"
    
    # Test age validation
    assert hm.validateAge("25") == True, "Valid age should pass"
    assert hm.validateAge("0") == False, "Zero age should fail"
    assert hm.validateAge("150") == False, "Age > 129 should fail"
    assert hm.validateAge("abc") == False, "Non-numeric age should fail"
    
    # Test gender validation
    assert hm.validateGender("M") == True, "M gender should pass"
    assert hm.validateGender("F") == True, "F gender should pass"
    assert hm.validateGender("X") == False, "Invalid gender should fail"
    
    # Test not empty validation
    assert hm.validateNotEmpty("Test", "Name") == True, "Non-empty should pass"
    assert hm.validateNotEmpty("", "Name") == False, "Empty should fail"
    assert hm.validateNotEmpty("   ", "Name") == False, "Whitespace should fail"
    
    print("✓ All validation functions work correctly")

def test_add_and_count():
    """Test adding records and counting"""
    print("Testing add and count operations...")
    
    import hospitalmanagment as hm
    
    # Add a test doctor
    test_doctor = ["D999", "Dr. Test", "40", "M", "Testing", "Tester", "9999999999"]
    result = hm.addRow(hm.doctorFile, test_doctor)
    assert result != False, "Adding doctor should succeed"
    
    # Verify record was added
    with open(hm.doctorFile, 'r') as f:
        records = list(csv.reader(f))
        found = any(row[0] == "D999" for row in records[1:])
        assert found, "Added doctor should be in file"
    
    print("✓ Add and count operations work correctly")

def cleanup_test_files():
    """Clean up test CSV files"""
    files = ['doctorDetails.csv', 'patientDetails.csv', 'staffDetails.csv']
    for f in files:
        if os.path.exists(f):
            os.remove(f)

def main():
    """Run all tests"""
    print("=" * 60)
    print("Hospital Management System - Test Suite")
    print("=" * 60)
    print()
    
    try:
        # Cleanup before tests
        cleanup_test_files()
        
        # Run tests
        test_csv_creation()
        test_id_generation()
        test_validation_functions()
        test_add_and_count()
        
        print()
        print("=" * 60)
        print("All tests passed successfully! ✓")
        print("=" * 60)
        
        # Cleanup after tests
        cleanup_test_files()
        
        return 0
    except AssertionError as e:
        print(f"\n✗ Test failed: {e}")
        cleanup_test_files()
        return 1
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        cleanup_test_files()
        return 1

if __name__ == "__main__":
    sys.exit(main())
