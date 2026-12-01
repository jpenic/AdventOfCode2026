from helpers import parser
from collections import Counter

input_data_array = parser.parse_into_array('input.txt')
input_data_counter = Counter(input_data_array)
print(input_data_counter)

def get_multiplication_result(list_of_tuples):
    result = 1
    for x in list_of_tuples:
        result *= int(x[0])
    return result

ordered_tuples = sorted(input_data_counter.items(), key=lambda item: -item[1])
most_common = ordered_tuples[:3]
print(most_common)
most_common_multiplied = get_multiplication_result(most_common)
print(most_common_multiplied)


least_common = ordered_tuples[-3:]
print(least_common)
least_common_multiplied = get_multiplication_result(least_common)
print(least_common_multiplied)
