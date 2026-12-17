# Last updated: 17/12/2026, 11:29:23
class Solution:
    def commonChars(self, words: list[str]) -> list[str]:
        word1=Counter(words[0])
        res=[]
        for word in words:
            word2=Counter(word)
            for char in word1:
                word1[char]=min(word1[char],word2[char])
        res=[]
        for wordx in word1:
            for i in range(word1[wordx]):
                    res.append(wordx)
        return res    
