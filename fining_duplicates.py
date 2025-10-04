def find_duplicates(arr):
    seen = set()
    duplicates = []

    for item in arr:
        if item in seen:
            if item not in duplicates:
                duplicates.append(item)
        else:
            seen.add(item)
    return duplicates

array = [1, 6, 7, 5, 4, 8, 9, 2, 3]
dupes = find_duplicates(array)

if dupes:
    print("The duplicates are: ", dupes)
else:
    print("Sorry! No duplicates found")
