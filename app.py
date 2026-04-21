import csv
import os
import random

def generate_ticket_nbr():
    return random.randint(100000, 999999)

def main():
    first_name = input("Enter first name: ").strip()
    last_name = input("Enter last name: ").strip()
    
    if not first_name or not last_name:
        print("First name and last name cannot be empty.")
        return
    
    ticket_nbr = generate_ticket_nbr()
    
    filename = 'tickets.csv'
    rows = []
    file_exists = os.path.exists(filename)
    
    if file_exists:
        with open(filename, 'r', newline='') as file:
            reader = csv.reader(file)
            rows = list(reader)
            # Check if header exists
            if not rows or rows[0] != ['first_name', 'last_name', 'ticket_nbr']:
                rows.insert(0, ['first_name', 'last_name', 'ticket_nbr'])
    else:
        rows = [['first_name', 'last_name', 'ticket_nbr']]
    
    # Check for duplicates (skip header)
    duplicate = False
    for row in rows[1:]:
        if len(row) >= 2 and row[0].lower() == first_name.lower() and row[1].lower() == last_name.lower():
            duplicate = True
            break
    
    if duplicate:
        print("Duplicate entry found. Not adding to file.")
    else:
        new_row = [first_name, last_name, str(ticket_nbr)]
        rows.append(new_row)
        print(f"Added entry: {first_name} {last_name} with ticket {ticket_nbr}")
    
    # Write back to file
    with open(filename, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(rows)

if __name__ == "__main__":
    main()