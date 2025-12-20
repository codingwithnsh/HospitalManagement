# -*- coding: utf-8 -*-
"""
Created on Mon Aug  4 23:22:53 2025

@author: Swapnil
"""

import csv
import os
import sys
import getpass
from tabulate import tabulate

doctorFile = 'doctorDetails.csv'
patientFile = 'patientDetails.csv'
staffFile = 'staffDetails.csv'

doctorHeader = ['DoctorID', 'Name', 'Age', 'Gender', 'Department', 'Post', 'Phone']
patientHeader = ['PatientID', 'Name', 'Age', 'Gender', 'Problems', 'Phone']
staffHeader = ['StaffID', 'Name', 'Age', 'Gender', 'WorkType', 'Phone']

adminPassword = "hospital123"
staffPassword = "staff123"

def ensureheader(filename, header):
    """Ensure CSV file exists with proper header."""
    try:
        if not os.path.exists(filename):
            with open(filename, 'w', newline='') as f:
                csv.writer(f).writerow(header)
            return
        with open(filename, 'r', newline='') as f:
            reader = list(csv.reader(f))
        if not reader or reader[0] != header:
            with open(filename, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(header)
                for row in reader:
                    if row != header and row:  # Avoid duplicate header or empty rows
                        writer.writerow(row)
    except PermissionError:
        print(f"Error: Permission denied to access {filename}")
        sys.exit(1)
    except Exception as e:
        print(f"Error initializing file {filename}: {e}")
        sys.exit(1)

def printHeader(title):
    print("\n" + "=" * 50)
    print(f"   {title}")
    print("=" * 50)

def printSubheader(title):
    print("\n" + "-" * 50)
    print(f"   {title}")
    print("-" * 50)

def printAdminMenu():
    printHeader("ADMIN MAIN MENU")
    print("1. Doctor Management")
    print("2. Staff Management")
    print("3. Analytics")
    print("4. Back")
    print("=" * 50)

def printDoctorMenu():
    printSubheader("Doctor Management")
    print("1. Create doctor file")
    print("2. Register new doctor")
    print("3. Display all doctors")
    print("4. Search doctor by any field")
    print("5. Update doctor")
    print("6. Delete a doctor record")
    print("7. Back")
    print("-" * 50)

def printStaffAdminMenu():
    printSubheader("Staff Management")
    print("1. Create staff file")
    print("2. Register new staff")
    print("3. Display all staff")
    print("4. Search staff by any field")
    print("5. Update staff")
    print("6. Delete a staff record")
    print("7. Back")
    print("-" * 50)

def printReceptionMenu():
    printHeader("RECEPTION MENU")
    print("1. New Patient")
    print("2. Existing Patient")
    print("3. Back")
    print("=" * 50)

def newPatientFlow():
    ensureheader(patientFile, patientHeader)
    patient = getPatientDetails()
    addRow(patientFile, patient)
    print("Patient registered successfully.")

    print("\nSearch doctor for this patient:")
    print("1. Search by Department")
    print("2. Search by Name")
    while True:
        search_choice = input("Select option: ").strip()
        if search_choice == '1':
            dept = input("Enter Department: ").strip()
            ensureheader(doctorFile, doctorHeader)
            results = []
            with open(doctorFile, 'r', newline='') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row['Department'].strip().lower() == dept.lower():
                        results.append([row[h] for h in doctorHeader])
            if results:
                print(tabulate(results, headers=doctorHeader, tablefmt="fancy_grid", showindex=True))
            else:
                print("No doctors found in this department.")
            break
        elif search_choice == '2':
            name = input("Enter Doctor Name: ").strip()
            ensureheader(doctorFile, doctorHeader)
            results = []
            with open(doctorFile, 'r', newline='') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row['Name'].strip().lower() == name.lower():
                        results.append([row[h] for h in doctorHeader])
            if results:
                print(tabulate(results, headers=doctorHeader, tablefmt="fancy_grid", showindex=True))
            else:
                print("No doctors found with this name.")
            break
        else:
            print("Invalid choice. Please enter 1 or 2.")

def existingPatientFlow():
    ensureheader(patientFile, patientHeader)
    pid = input("Enter PatientID: ").strip()
    found = False
    with open(patientFile, 'r', newline='') as f:
        reader = list(csv.reader(f))
        header, records = reader[0], reader[1:]
        for row in records:
            if row and row[header.index('PatientID')].strip() == pid:
                print("\nCurrent patient details:")
                print(tabulate([row], headers=header, tablefmt="fancy_grid"))
                found = True
                break
    if not found:
        print("Patient not found!")
        return

    update_choice = input("Would you like to update patient details? (y/n): ").lower()
    if update_choice == 'y':
        updateRecord(patientFile, "PatientID", pid, patientHeader)

    print("\nSearch doctor for this patient:")
    print("1. Search by Department")
    print("2. Search by Name")
    while True:
        search_choice = input("Select option: ").strip()
        if search_choice == '1':
            dept = input("Enter Department: ").strip()
            ensureheader(doctorFile, doctorHeader)
            results = []
            with open(doctorFile, 'r', newline='') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row['Department'].strip().lower() == dept.lower():
                        results.append([row[h] for h in doctorHeader])
            if results:
                print(tabulate(results, headers=doctorHeader, tablefmt="fancy_grid", showindex=True))
            else:
                print("No doctors found in this department.")
            break
        elif search_choice == '2':
            name = input("Enter Doctor Name: ").strip()
            ensureheader(doctorFile, doctorHeader)
            results = []
            with open(doctorFile, 'r', newline='') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row['Name'].strip().lower() == name.lower():
                        results.append([row[h] for h in doctorHeader])
            if results:
                print(tabulate(results, headers=doctorHeader, tablefmt="fancy_grid", showindex=True))
            else:
                print("No doctors found with this name.")
            break
        else:
            print("Invalid choice. Please enter 1 or 2.")

def receptionMenu():
    while True:
        printReceptionMenu()
        choice = input("Select option: ").strip()
        if choice == '1':
            newPatientFlow()
        elif choice == '2':
            existingPatientFlow()
        elif choice == '3':
            print("Logging out from Reception. Returning to Main Menu.")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")

def validateNotEmpty(text, fieldname):
    if not text.strip():
        print(f"Error: {fieldname} cannot be empty.")
        return False
    return True

def validatePhone(phone):
    if not (phone.isdigit() and len(phone) == 10):
        print("Error: Invalid phone number! Must be 10 digits.")
        return False
    return True

def validateGender(gender):
    if gender.strip().upper() not in ['M', 'F']:
        print("Error: Invalid gender! Enter 'M' or 'F'.")
        return False
    return True

def validateAge(age):
    if not (age.isdigit() and 0 < int(age) < 130):
        print("Error: Invalid age! Must be a number between 1 and 129.")
        return False
    return True


def makeId(filename, prefix, idCol):
    ensureheader(filename, {
        staffFile: staffHeader,
        doctorFile: doctorHeader,
        patientFile: patientHeader,
    }[filename])
    lastId = 0
    with open(filename, 'r') as f:
        reader = list(csv.reader(f))
        if len(reader) > 1:
            ids = [row[0] for row in reader[1:] if row]
            nums = [int(i[len(prefix):]) for i in ids if i.startswith(prefix) and i[len(prefix):].isdigit()]
            if nums:
                lastId = max(nums)
    newId = f"{prefix}{str(lastId+1).zfill(3)}"
    return newId

def confirm(message):
    while True:
        ans = input(f"{message} (y/n): ").lower()
        if ans == 'y':
            return True
        elif ans == 'n':
            return False
        else:
            print("Please enter y or n.")

def createFile(filename, header):
    ensureheader(filename, header)
    print(f"File {filename} created or already exists with proper header.")

def showHeader(filename):
    ensureheader(filename, {
        staffFile: staffHeader,
        doctorFile: doctorHeader,
        patientFile: patientHeader,
    }[filename])
    with open(filename, 'r') as f:
        reader = csv.reader(f)
        header = next(reader)
        print(f"Header of {filename}: {header}")

def addRow(filename, row):
    """Add a new row to the CSV file."""
    try:
        ensureheader(filename, {
            staffFile: staffHeader,
            doctorFile: doctorHeader,
            patientFile: patientHeader,
        }[filename])
        with open(filename, 'a', newline='') as f:
            csv.writer(f).writerow(row)
        print(f"New entry added to {filename}.")
    except Exception as e:
        print(f"Error adding record: {e}")
        return False
    return True

def showAll(filename, sortCol=None, descending=False):
    """Display all records from a CSV file."""
    try:
        ensureheader(filename, {
            staffFile: staffHeader,
            doctorFile: doctorHeader,
            patientFile: patientHeader,
        }[filename])
        with open(filename, 'r') as f:
            reader = list(csv.reader(f))
        if not reader or len(reader) < 2:
            print("No records found.")
            return
        header, records = reader[0], reader[1:]
        if sortCol and sortCol in header:
            idx = header.index(sortCol)
            records.sort(key=lambda x: x[idx], reverse=descending)
        print(tabulate(records, headers=header, tablefmt="fancy_grid", showindex=True))
    except Exception as e:
        print(f"Error displaying records: {e}")

def searchByField(filename, header):
    """Search records by any field."""
    try:
        ensureheader(filename, header)
        printSubheader("Search Record")
        print(f"Fields: {', '.join(header)}")
        field = input("Field to search by: ").strip()
        if field not in header:
            print("Invalid field name.")
            return
        value = input(f"Value to search in {field}: ").strip()
        with open(filename, 'r') as f:
            reader = csv.DictReader(f)
            results = [row for row in reader if row.get(field, "").strip().lower() == value.lower()]
            if results:
                print(tabulate([ [r[h] for h in header] for r in results], headers=header, tablefmt="fancy_grid", showindex=True))
                print(f"Total found: {len(results)}")
            else:
                print("No matching record found.")
    except Exception as e:
        print(f"Error searching records: {e}")

def updateRecord(filename, idCol, idVal, header):
    """Update a record in the CSV file."""
    try:
        ensureheader(filename, header)
        with open(filename, 'r') as f:
            rows = list(csv.reader(f))
        updated = False
        with open(filename, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(header)
            for row in rows[1:]:
                if row and row[header.index(idCol)].strip() == str(idVal).strip():
                    print("Fields to update:")
                    for idx, colname in enumerate(header[1:], 1):
                        print(f"{idx}: {colname}")
                    fieldChoice = input("Choose field number or 'all' to update all: ")
                    updates = {}
                    if fieldChoice == 'all':
                        for col in header[1:]:
                            val = input(f"New value for {col}: ")
                            updates[col] = val
                    else:
                        try:
                            idx = int(fieldChoice)
                            col = header[idx]
                            val = input(f"New value for {col}: ")
                            updates[col] = val
                        except (ValueError, IndexError):
                            print("Invalid field choice.")
                            writer.writerow(row)
                            continue
                    for key, val in updates.items():
                        if key in header:
                            row[header.index(key)] = str(val)
                    updated = True
                writer.writerow(row)
        print("Record updated." if updated else "No record found.")
    except Exception as e:
        print(f"Error updating record: {e}")

def deleteDoctorRecord():
    """Delete a doctor record by ID."""
    try:
        ensureheader(doctorFile, doctorHeader)
        printSubheader("Delete Doctor Record")
        id_val = input("Enter DoctorID to delete: ").strip()
        with open(doctorFile, 'r') as f:
            rows = list(csv.reader(f))
        deleted = False
        with open(doctorFile, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(doctorHeader)
            for row in rows[1:]:
                if row and row[doctorHeader.index("DoctorID")].strip() != id_val:
                    writer.writerow(row)
                else:
                    deleted = True
        print("Record deleted." if deleted else "No matching record found.")
    except Exception as e:
        print(f"Error deleting doctor record: {e}")

def deleteStaffRecord():
    """Delete a staff record by ID."""
    try:
        ensureheader(staffFile, staffHeader)
        printSubheader("Delete Staff Record")
        id_val = input("Enter StaffID to delete: ").strip()
        with open(staffFile, 'r') as f:
            rows = list(csv.reader(f))
        deleted = False
        with open(staffFile, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(staffHeader)
            for row in rows[1:]:
                if row and row[staffHeader.index("StaffID")].strip() != id_val:
                    writer.writerow(row)
                else:
                    deleted = True
        print("Record deleted." if deleted else "No matching record found.")
    except Exception as e:
        print(f"Error deleting staff record: {e}")

def getDoctorDetails():
    ensureheader(doctorFile, doctorHeader)
    printSubheader("Enter Doctor Details")
    docId = makeId(doctorFile, "D", "DoctorID")
    print(f"Doctor ID assigned: {docId}")
    while True:
        name = input("Name: ")
        if validateNotEmpty(name, "Name"):
            break
    while True:
        age = input("Age: ")
        if validateAge(age):
            break
    while True:
        gender = input("Gender (M/F): ")
        if validateGender(gender):
            gender = gender.strip().upper()
            break
    while True:
        dept = input("Department: ")
        if validateNotEmpty(dept, "Department"):
            break
    while True:
        post = input("Post: ")
        if validateNotEmpty(post, "Post"):
            break
    while True:
        phone = input("Phone (10 digits): ")
        if validatePhone(phone):
            break
    return [docId, name, age, gender, dept, post, phone]

def getPatientDetails():
    ensureheader(patientFile, patientHeader)
    printSubheader("Enter Patient Details")
    pid = makeId(patientFile, "P", "PatientID")
    print(f"Patient ID assigned: {pid}")
    while True:
        name = input("Name: ")
        if validateNotEmpty(name, "Name"):
            break
    while True:
        age = input("Age: ")
        if validateAge(age):
            break
    while True:
        gender = input("Gender (M/F): ")
        if validateGender(gender):
            gender = gender.strip().upper()
            break
    while True:
        problems = input("Problems: ")
        if validateNotEmpty(problems, "Problems"):
            break
    while True:
        phone = input("Phone (10 digits): ")
        if validatePhone(phone):
            break
    return [pid, name, age, gender, problems, phone]

def getStaffDetails():
    ensureheader(staffFile, staffHeader)
    printSubheader("Enter Staff Details")
    sid = makeId(staffFile, "S", "StaffID")
    print(f"Staff ID assigned: {sid}")
    while True:
        name = input("Name: ")
        if validateNotEmpty(name, "Name"):
            break
    while True:
        age = input("Age: ")
        if validateAge(age):
            break
    while True:
        gender = input("Gender (M/F): ")
        if validateGender(gender):
            gender = gender.strip().upper()
            break
    while True:
        workType = input("Work Type: ")
        if validateNotEmpty(workType, "Work Type"):
            break
    while True:
        phone = input("Phone (10 digits): ")
        if validatePhone(phone):
            break
    return [sid, name, age, gender, workType, phone]

def analyticsMenu():
    printSubheader("Analytics")
    print("1. Total doctors")
    print("2. Doctors by department")
    print("3. Total staff")
    print("4. Back")
    while True:
        choice = input("Select analytics type: ").strip()
        if choice == '1':
            countRecords(doctorFile, "Doctors")
        elif choice == '2':
            doctorsByDepartment()
        elif choice == '3':
            countRecords(staffFile, "Staff")
        elif choice == '4':
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3 or 4.")

def countRecords(filename, entityName):
    ensureheader(filename, {
        staffFile: staffHeader,
        doctorFile: doctorHeader,
        patientFile: patientHeader,
    }[filename])
    with open(filename, 'r') as f:
        reader = list(csv.reader(f))
    total = len(reader) - 1 if len(reader) > 1 else 0
    print(f"Total {entityName}: {total}")

def doctorsByDepartment():
    ensureheader(doctorFile, doctorHeader)
    with open(doctorFile, 'r') as f:
        reader = list(csv.reader(f))
    header, records = reader[0], reader[1:]
    deptIdx = header.index("Department")
    deptCount = {}
    for row in records:
        if row:
            dept = row[deptIdx].strip()
            if dept:
                deptCount[dept] = deptCount.get(dept, 0) + 1
    if deptCount:
        print(tabulate([[k, v] for k, v in deptCount.items()], headers=["Department", "Doctor Count"], tablefmt="fancy_grid"))
    else:
        print("No doctors found.")

def adminDoctor():
    while True:
        printDoctorMenu()
        choice = input("Select option: ").strip()
        if choice == '1':
            createFile(doctorFile, doctorHeader)
        elif choice == '2':
            addRow(doctorFile, getDoctorDetails())
        elif choice == '3':
            showAll(doctorFile)
        elif choice == '4':
            searchByField(doctorFile, doctorHeader)
        elif choice == '5':
            idVal = input("Enter DoctorID to update: ")
            updateRecord(doctorFile, "DoctorID", idVal, doctorHeader)
        elif choice == '6':
            deleteDoctorRecord()
        elif choice == '7':
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")

def adminStaff():
    while True:
        printStaffAdminMenu()
        choice = input("Select option: ").strip()
        if choice == '1':
            createFile(staffFile, staffHeader)
        elif choice == '2':
            addRow(staffFile, getStaffDetails())
        elif choice == '3':
            showAll(staffFile)
        elif choice == '4':
            searchByField(staffFile, staffHeader)
        elif choice == '5':
            idVal = input("Enter StaffID to update: ")
            updateRecord(staffFile, "StaffID", idVal, staffHeader)
        elif choice == '6':
            deleteStaffRecord()
        elif choice == '7':
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")

def main():
    while True:
        printHeader("WELCOME TO HOSPITAL DATABASE MANAGEMENT SYSTEM")
        print("1. Admin Login")
        print("2. Reception Login")
        print("3. Exit")
        print("=" * 50)
        loginType = input("Select option: ").strip()
        if loginType == '1':
            # Admin login loop
            while True:
                password = getpass.getpass("Admin Password: ")
                if password != adminPassword:
                    print("Wrong password! Try again or type 'exit' to go back.")
                    if password.strip().lower() == 'exit':
                        break
                else:
                    print("Welcome, Admin!")
                    while True:
                        printAdminMenu()
                        choice = input("Select category: ").strip()
                        if choice == '1':
                            adminDoctor()
                        elif choice == '2':
                            adminStaff()
                        elif choice == '3':
                            analyticsMenu()
                        elif choice == '4':
                            print("Logging out from Admin. Returning to Main Menu.")
                            break
                        else:
                            print("Invalid choice. Please enter 1, 2, 3 or 4.")
                    break  # back to main login menu after Admin logout
        elif loginType == '2':
            # Reception login loop
            while True:
                password = getpass.getpass("Reception Password: ")
                if password != staffPassword:
                    print("Wrong password! Try again or type 'exit' to go back.")
                    if password.strip().lower() == 'exit':
                        break
                else:
                    print("Welcome, Reception!")
                    receptionMenu()
                    break  # back to main login menu after Reception logout
        elif loginType == '3':
            print("Thank you for using the Hospital Database Management System. Goodbye!")
            break
        else:
            print("Invalid option. Please enter 1, 2 or 3.")

if __name__ == "__main__":
    main()