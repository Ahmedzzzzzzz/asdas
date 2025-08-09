def longest_consecutive(nums):
    if not nums:
        return 0
    nums = set(nums)
    longest = 0
    for num in nums:
        if num - 1 not in nums:
            length = 1
            while num + length in nums:
                length += 1
            longest = max(longest, length)
    return longest

nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
print("Length of longest consecutive sequence:", longest_consecutive(nums))


