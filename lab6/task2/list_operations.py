def sort_list(lst, reverse=False):
    return sorted(lst, reverse=reverse)

def search_element(lst, value):
    try:
        return lst.index(value)
    except ValueError:
        return -1

def search_sequence(lst, sequence):
    n = len(sequence)
    for i in range(len(lst) - n + 1):
        if lst[i:i+n] == sequence:
            return i
    return -1

def find_five_min(lst):
    return sorted(lst)[:5]

def find_five_max(lst):
    return sorted(lst, reverse=True)[:5]

def calculate_average(lst):
    if not lst:
        return 0
    return sum(lst) / len(lst)

def remove_duplicates(lst):
    seen = set()
    result = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result
