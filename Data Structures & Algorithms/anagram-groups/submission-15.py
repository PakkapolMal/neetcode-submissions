from collections import defaultdict      

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        BASE = ord('a')
        hash_table = defaultdict(list)
        for word in strs:
            if len(word) < 100:
                key = "".join(sorted(word))
            else:
                key = [0] * 26
                for char in word:
                    key[ord(char)-BASE] += 1   
                key = tuple(key)
            hash_table[key].append(word)
        return list(hash_table.values())