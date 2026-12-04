def twoSum(nums: list[int], target: int) -> list[int]:

    for i in range(len(nums)) :
        for j in range(i+1,len(nums)):
            total=nums[i] + nums[j]
            if total == target:
                return [i,j]
        

nums=[2,7,11,15]
target=9
print(twoSum(nums,target))