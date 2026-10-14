from typing import List

def twoSum(nums: List[int], target: int) -> List[int]:
    visited = {} # empty dict
    for i,n in enumerate(nums):
        if (target-n) in visited:
            return [visited[target-n], i] 
        visited[n]=i # inserting after check so the same element isn't used twice in the sum
    return [-1, -1] # return dummy values if errors, should not happend under the assignment asssumptions

if __name__ == "__main__":
    print("=== Example 1 ===")
    print("Input: nums=[2,7,11,15], target=9")
    print(f"Output: {twoSum([2,7,11,15], 9)} (Should be [0, 1])")
    print()
    print("=== Example 2 ===")
    print("Input: nums=[3,2,4], target=6")
    print(f"Output: {twoSum([3,2,4], 6)} (Should be [1, 2])")
    print()
    print("=== Example 3 ===")
    print("Input: nums=[3,3], target=6")
    print(f"Output: {twoSum([3,3], 6)} (Should be [0, 1])")