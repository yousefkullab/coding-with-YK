# Understand 
# Input array of string, intger k
# Output return the k most frequent strings 
# Note: the answer must be sorted by the frequncy form highest to lowest

# Example 
# words = ["i", "love", "leetcode", "i", "love", "coding"], k = 2
# ["i", "love"]

# Use hash table ( dict )
# code
class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        x = {}
        # count frequencies
        for i in words:
            x[i] = x.get(i, 0) +1
        # sort by frequency, then alpabetically
        res = sorted(x.items(), key=lambda item:(-item[1], item[0]))
        # extract top k words
        k_res = res[:k]
        return [item[0] for item in k_res]
    
s = Solution()
res = s.topKFrequent(["i", "love", "leetcode", "i", "love", "coding"], k = 2)
print(res)

# Complexity Time O(n logn), Space O(m)
    
    