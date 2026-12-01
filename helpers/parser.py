

def parse_into_array(input_path):
    with open(input_path) as input_data:
        input_data_array = input_data.read().split()
    return input_data_array