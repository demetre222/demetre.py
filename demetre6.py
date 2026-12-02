persons = [
    ('Kelly', 'Simpson', 26),
    ('Erika', 'Stephens', 24),
    ('Cheryl', 'Dunn', 30),
    ('Amy', 'Larsen', 49),
    ('Christine', 'Gordon', 23),
    ('Monica', 'Huff', 38),
    ('David', 'Nixon', 36),
    ('Cindy', 'Escobar', 41),
    ('Cindy', 'White', 33),
    ('Joel', 'Hall', 43),
    ('Steven', 'Winters', 28),
    ('Alex', 'Cole', 68),
    ('Alex', 'Smith', 32),
    ('Alex', 'White', 42),
    ('Brittany', 'Thompson', 18),
    ('Ernest', 'Young', 43),
    ('Traci', 'Wells', 38),
    ('Andrew', 'Flores', 61),
    ('Christopher', 'Lewis', 29),
    ('Kevin', 'Willis', 57),
    ('Kayla', 'Lucas', 28),
    ('Michelle', 'Rush', 43),
    ('Thomas', 'Mason', 37)
]

while True:
    first_name = input("შეიყვანეთ სახელი (ან 'stop' გამოსასვლელად): ").strip()
    if first_name.lower() == "stop":
        print("პროგრამა გაჩერდა.")
        break

    # ვამოწმებთ, არსებობს თუ არა ასეთი სახელი სიაში
    matching_by_name = [person for person in persons if person[0].lower() == first_name.lower()]

    if not matching_by_name:
        print("მოცემული სახელი სიაში არ არის.")
        continue

    last_name = input("შეიყვანეთ გვარი (ან 'stop' გამოსასვლელად): ").strip()
    if last_name.lower() == "stop":
        print("პროგრამა გაჩერდა.")
        break

    # ვამოწმებთ, ემთხვევა თუ არა გვარი არჩეულ სახელს
    found_person = None
    for name, surname, age in matching_by_name:
        if surname.lower() == last_name.lower():
            found_person = (name, surname, age)
            break

    if found_person:
        print(f"{found_person[0]} {found_person[1]} — ასაკი: {found_person[2]}")
    else:
        print("მოცემული გვარი ამ სახელთან სიაში არ მოიძებნა.")