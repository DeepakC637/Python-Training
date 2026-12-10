def median(nums):
    nums = sorted(nums)
    n = len(nums)
    mid = n // 2
    if n % 2 == 1:
        return nums[mid]
    return (nums[mid - 1] + nums[mid]) / 2.0

print(median([7, 1, 5, 3, 9]))  
print(median([4, 1, 3, 2]))     