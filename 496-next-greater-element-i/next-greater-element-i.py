class Solution:
    def nextGreaterElement(self, nums1, nums2):
        res = []

        for x in nums1:
            greater = -1

            for i in range(nums2.index(x) + 1, len(nums2)):
                if nums2[i] > x:
                    greater = nums2[i]
                    break

            res.append(greater)

        return res