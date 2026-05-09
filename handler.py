import csv
import os

# filename = "Criminal_count.csv"
# num=0
# with open(filename, 'w') as csvfile:
#     csvwriter = csv.writer(csvfile)
#     csvwriter.writerow([5])
def insertData(data):
    field=['Name', "Father's Name", "Gender", "DOB","Crimes"]
    x=[data['Name'], data["Father's Name"], data['Gender'], data['DOB(yyyy-mm-dd)'], data['Crimes Done']]
    filen = "Criminal.csv"
    
    # Check if file exists to determine rowId
    rowId = 1
    if os.path.exists(filen):
        with open(filen, 'r') as csvfile:
            reader = csv.reader(csvfile)
            rows = list(reader)
            rowId = len(rows)  # Header is row 0, first data row is row 1
    
    # Append mode to avoid overwriting existing data
    with open(filen, 'a', newline='') as csvfile:
        csvwriter = csv.writer(csvfile)
        # Only write header if file doesn't exist
        if not os.path.exists(filen) or os.path.getsize(filen) == 0:
            csvwriter.writerow(field)
        csvwriter.writerow(x)
    
    return rowId

def retrieveData(name):
    id = None
    crim_data = None
    filen = "Criminal.csv"
    
    if not os.path.exists(filen):
        return (None, None)
    
    with open(filen, 'r') as csvfile:
        reader = csv.DictReader(csvfile)
        for i, row in enumerate(reader, start=1):
            if row['Name'].lower() == name.lower():
                id = i
                crim_data = {
                    "Name": row['Name'],
                    "Father's Name": row["Father's Name"],
                    "Gender": row['Gender'],
                    "DOB(yyyy-mm-dd)": row['DOB'],
                    "Crimes Done": row['Crimes']
                }
                break
    
    return (id, crim_data)

# def insertData(data):
#     print(data['Name'])
#     rowId=0
#     db=sqlite3.connect('profile.db')
#     cursor=db.cursor()
#     print("Opened Database")

#     query = "INSERT INTO criminaldata VALUES(NAME,FATHER NAME, GENDER, DOB, CRIMES);" % \
#             (data['Name'], data["Father's Name"], data['Gender'],
#              data['DOB(yyyy-mm-dd)'], data['Crimes Done'])

#     cursor.execute(query)
#     db.commit()
#     rowId=cursor.lastrowid
#     print("RowId %d" % rowId)

#     print("Record Created")
#     db.close()
#     return rowId



# def insertData(data):
#     # print(data)
# 	rowId = 0
# 	db = sqlite3.connect('test.db')
#     cursor = db.cursor()
#     # cursor=db.cursor()
# 	print("Opened database Succesfully")

# 	query = "INSERT INTO criminaldata VALUES(0, '%s', '%s', '%s', '%s', '%s', '%s', '%s', '%s', '%s', '%s');" % \
#             (data["Name"], data["Father's Name"], data["Mother's Name"], data["Gender"],
#              data["DOB(yyyy-mm-dd)"], data["Blood Group"], data["Identification Mark"],
#              data["Nationality"], data["Religion"], data["Crimes Done"])

#     cursor.execute(query)
#     db.commit()
#     rowId = cursor.lastrowid
#     print("data stored on row %d" % rowId)

#     db.commit()
# 	print ("Records created successfully");
# 	db.close()
# 	return rowId
