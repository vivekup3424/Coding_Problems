from typing import List
class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        temp  = ""
        min_length = min(len(word1),len(word2))
        for i in range(min_length):
                temp += word1[i]
                temp += word2[i]
        temp += word1[min_length:]
        temp += word2[min_length:]
        return temp