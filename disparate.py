last_parent = None
records = []

while True:
    try:
        input_ = input()
        if input_ == "":
            break
        record = input_.split(',')
        records.append(record)
    except EOFError:
        break

valid_parent_acronyms = set()
invalid_parent_acronyms = set()
for i in range(len(records)):
    if records[i][-1][1] == "P":
        if records[i][2] in valid_parent_acronyms:
            valid_parent_acronyms.remove(records[i][2])
            invalid_parent_acronyms.add(records[i][2])
        if records[i][2] == records[i + 1][2]:
            if not records[i][2] in invalid_parent_acronyms:
                valid_parent_acronyms.add(records[i][2])

valid_records = []
for i in range(len(records)):
    if not records[i][2] in valid_parent_acronyms:
        continue

    if records[i][-1][1] == "P":
        if not records[i][2] == records[i + 1][2]:
            continue
    valid_records.append(records[i])

current_parent_index = None
for i in range(len(valid_records)):
    if valid_records[i][-1][1] == "P":
        current_parent_index = i
        continue

    if not valid_records[current_parent_index][2] == valid_records[i][2]:
        continue
    if valid_records[current_parent_index][4] == '???':
        continue
    elif valid_records[current_parent_index][4] == '':
        valid_records[current_parent_index][4] = valid_records[i][4]
    elif not valid_records[current_parent_index][4] == valid_records[i][4]:
        valid_records[current_parent_index][4] = '???'

current_parent_index = None
for i in range(len(valid_records)):
    if valid_records[i][-1][1] == "P":
        current_parent_index = i
        continue
    valid_records[i].append(valid_records[current_parent_index][0])

valid_records = sorted(valid_records, key=lambda x: x[2])
start = None
for i in range(len(valid_records)):
    if start is None:
        start = i
    if valid_records[i][-1][1] == "P":
        parent_record = valid_records[i]
        del (valid_records[i])
        valid_records.insert(start, parent_record)
        start = None

def record_to_string(record):
    rec_string = ','.join(record)
    print(rec_string)

for record in valid_records:
    record_to_string(record)