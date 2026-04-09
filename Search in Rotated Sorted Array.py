class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        # Step 1: Find pivot (minimum element index)
        def findPivot(nums):
            start, end = 0, len(nums) - 1
            
            while start < end:
                mid = (start + end) // 2
                
                if nums[mid] > nums[end]:
                    start = mid + 1
                else:
                    end = mid
                    
            return start
        
        # Step 2: Standard binary search
        def binarySearch(nums, start, end, target):
            while start <= end:
                mid = (start + end) // 2
                
                if nums[mid] == target:
                    return mid
                elif nums[mid] < target:
                    start = mid + 1
                else:
                    end = mid - 1
                    
            return -1
        
        start = findPivot(nums)
        end = len(nums) - 1
        
        # Step 3: Decide which half to search
        if nums[start] <= target <= nums[-1]:
            return binarySearch(nums, start, end, target)
        else:
            return binarySearch(nums, 0, start - 1, target)
