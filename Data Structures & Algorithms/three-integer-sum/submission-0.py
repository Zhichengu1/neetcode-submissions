class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # are all distinct
        # target = nums[i] + nums[j] + nums[k] == 0 and i != j and j != k and k != i
        # rework the problem  nums[i] + nums[j] = -nums[k]
        nums.sort()
        print(nums)
        ans = []
        seen = set()
        for i in range(len(nums)-2):
            l = i + 1
            r = len(nums)-1
            while l < r:
                total = nums[l] + nums[r]
                if total > -nums[i]:
                    r -= 1
                elif total < -nums[i]:
                    l += 1
                else:
                    triplet = (nums[i], nums[l], nums[r])
                    if triplet not in seen:
                        ans.append([nums[i], nums[l], nums[r]])
                        seen.add(triplet)
                    l += 1
                    r -= 1
        return ans





        