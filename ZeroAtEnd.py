nums = [0, 3, 0, 5, 8, 0]
k = 0
for i in range(len(nums)):
    if nums[i] != 0:
        nums[k] = nums[i]
        k += 1
while k < len(nums):
    nums[k] = 0
    k += 1
print(nums) 