def intersection(a, b):
    result = []
    i, j = 0, 0

    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            result.append(a[i])
            i += 1
            j += 1
        elif a[i] < b[j]:
            i += 1
        else:
            j += 1

    return result

# Input
n = int(input("Enter size of array 1: "))
a = list(map(int, input("Enter sorted elements: ").split()))

m = int(input("Enter size of array 2: "))
b = list(map(int, input("Enter sorted elements: ").split()))

print("Intersection:", intersection(a, b))