class Solution:

    def encode(self, strs: List[str]) -> str:
        messege = ""
        for word in strs:
            messege += str(len(word)) + "|" + word
        return messege

    def decode(self, s: str) -> List[str]:
        result = []
        while(len(s)>0):
            word_size = s.split('|',1)[0]
            left = s.split('|',1)[1]
            word = left[:int(word_size)]
            result.append(word)
            s = left[int(word_size):]
        return result