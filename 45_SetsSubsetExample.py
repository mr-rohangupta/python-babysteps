import itertools

original_set = {1,2,3,4}

is_subset = {1,2}.issubset(original_set)

print("Is Subset ", is_subset)

subsets_with_two_elements = [set(subset) for subset in itertools.combinations(original_set,2)]

print('Subsets with two elements ',subsets_with_two_elements)