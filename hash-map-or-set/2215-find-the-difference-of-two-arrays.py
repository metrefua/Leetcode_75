class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        hashtable = {
            "nums1" : [],
            "nums2" : []
        }

        answer = []

        for num in nums1:
            if (num not in nums2) and (num not in hashtable["nums1"]):
                hashtable['nums1'].append(num)
                
        for num in nums2:
            if (num not in nums1) and (num not in hashtable["nums2"]):
                hashtable['nums2'].append(num)
        
        answer.append(hashtable["nums1"])
        answer.append(hashtable["nums2"])
        return answer