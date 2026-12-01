from collections import defaultdict

class HashKey:
    def __init__(self, word):
        self.key = [0 for _ in range(26)]
        for char in word:
            self.key[ord(char)-ord('a')] += 1   
        self.key = "".join(str(self.key))  

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_table = defaultdict(list)
        for word in strs:
            # key = "".join(sorted(word))
            key = HashKey(word).key
            hash_table[key].append(word)
        return list(hash_table.values())