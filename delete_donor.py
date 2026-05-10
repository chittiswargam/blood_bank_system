import sqlite3

# Ask which donor to delete
donor_id = int(input("Enter the ID of donor to delete: "))

# Connect to the database
con = sqlite3.connect("database.db")
cur = con.cursor()

# Delete the donor
cur.execute("DELETE FROM donors WHERE id=?", (donor_id,))
con.commit()
con.close()

print(f"Donor with ID {donor_id} deleted successfully!")