class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        low, high = 0, n-1

        while low <= high:
            if (low + high) % 2 == 0:
                mid = int((low + high)/2)
            else:
                mid = int((low + high + 1)/2)
            
            if target < nums[mid]:
                high = mid-1
            elif target > nums[mid]:
                low = mid+1
            else:
                return mid
        
        return -1
