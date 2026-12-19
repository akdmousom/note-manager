
while True:
    print('\nNote Manager | Chose Option')
    print('1. List All Note')
    print('2. Add  New Note')
    print('3. Update Note')
    print('4. Delete Note')
    print('5. Exit Note Manager')

    optionSelect = input("Enter Option: ")

    match optionSelect:
        case "1":
            show_all_notes(notes)



