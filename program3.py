data = {"b": "banana", "a": "apple", "c": "cherry"}

sorted_by_keys = dict(sorted(data.items()))
sorted_by_values = dict(
    sorted(data.items(), key=lambda item: item[1])
)

print("Original:", data)
print("Sorted by keys:", sorted_by_keys)
print("Sorted by values:", sorted_by_values)