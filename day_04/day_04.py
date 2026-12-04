
def get_barcodes(path):
    barcode_list = []
    with open(path) as input_data:
        for line in input_data.readlines():
            barcode_list.append(line.strip())
    return barcode_list

def get_unique_instructions(code):
    unique = set()
    count = 0
    for instr in code:
        if instr not in unique and instr != '?':
            unique.update(instr)
            count += 1
    return count, unique


def length_is_possible(code, length):
    instructions = ['.'] * length
    for i in range(len(code)):
        if code[i] != '?':
            position = i % length
            if instructions[position] == '.' \
                or instructions[position] == code[i]:
                instructions[position] = code[i]
            else:
                return False
    return True


def get_num_of_instructions(barcode):
    unique_num, unique_set = get_unique_instructions(barcode)
    for length in range(unique_num, len(barcode)):
        if length_is_possible(barcode, length):
            return length
    return len(barcode)




barcodes = get_barcodes('input.txt')
total_num_of_instructions = 0

for barcode in barcodes:
    curr_num = get_num_of_instructions(barcode)
    # print("For", barcode, "found", curr_num)
    total_num_of_instructions += curr_num if curr_num != 0 else 1

print("Total number of instructions needed:", total_num_of_instructions)