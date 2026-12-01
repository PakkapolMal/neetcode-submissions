from collections import defaultdict      

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_table = defaultdict(list)
        for word in strs:
            if len(strs) < 100:
                key = "".join(sorted(word))
            else:
                key = [0 for _ in range(26)]
                for char in word:
                    key[ord(char)-ord('a')] += 1   
                key = tuple(key)
            hash_table[key].append(word)
        return list(hash_table.values())