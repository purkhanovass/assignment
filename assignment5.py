import json
from math import ceil 

def parse_line(line):
    line = line.strip()
    l = line.split(",")
    if len(l) != 2:
        raise ValueError("expected 2 values")
    fruit = l[0].strip().lower()

    kg_str = l[1].strip()

    if not kg_str.isdigit():
        raise ValueError("kg must be a whole number")
    kg = int(kg_str)


    if kg>500 or kg<1 :
        raise ValueError("kg must be from 1 to 500")

    return (fruit, kg)

assert parse_line("apple,120\n") == ("apple", 120)
assert parse_line(" Pear , 45 ") == ("pear", 45)


def trucks_needed(kg):
    return ceil(kg/100) 


assert trucks_needed(250) == 3
assert trucks_needed(200) == 2
assert trucks_needed(1) == 1



def load_totals(filename):
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except FileNotFoundError as er:
        return {}


assert load_totals("no_such_file.json") == {}  

stock = load_totals("totals.json")

lines = []
found = True


try:
    with open("today.csv", 'r') as td:
        td.readline()
        for line in td:
            lines.append(line.strip())

except FileNotFoundError as nf:
    print("File today.csv not found")
    found = False


if found:
    accepted = 0
    rejected = 0
    today_kg = 0

    errors = []
    top_fruit = ""
    top_kg = 0
    for i in range(len(lines)):
        if lines[i]:                                  
            try:
                fruit, kg = parse_line(lines[i])
                stock[fruit] = stock.get(fruit, 0) + kg  
                today_kg += kg                           
                accepted +=1

            except ValueError as error:
                rejected +=1
                errors.append(f'line {i + 2}: {error}') 

    with open("errors.txt", 'w') as fr:

        for error in errors:
            fr.write(error+"\n")

    with open("totals.json", 'w') as ft:
        json.dump(stock, ft, indent=2)

    with open("history.txt", 'a') as h:
        h.write(f"{accepted} accepted, {rejected} rejected, {today_kg} kg\n")   


    print(f'Accepted deliveries: {accepted}')
    print(f'Rejected deliveries: {rejected}')
    print(f'Kilograms today: {today_kg}')
    print(f'Trucks needed: {trucks_needed(today_kg)}')


    if stock:
        print("Totals:")
        for fruit, kg in stock.items():
            print(f'  {fruit}: {kg}')
            if kg > top_kg:
                top_kg = kg
                top_fruit = fruit
        print(f'Top fruit: {top_fruit} ({top_kg} kg)')
    else:
        print("Totals: none")