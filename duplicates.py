def find_duplicates(nums):
    count = {}
    for num in nums:
        count[num] = count.get(num, 0) + 1

    duplicates = [num for num, freq in count.items() if freq > 1]

    return sorted(duplicates)


# Example usage:
print(find_duplicates([4, 3, 2, 7, 8, 2, 3, 1]))  # Output: [2, 3]
print(find_duplicates([1, 2, 3, 4]))  # Output: []
