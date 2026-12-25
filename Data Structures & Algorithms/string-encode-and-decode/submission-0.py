class Solution:

    def encode(self, strs: List[str]) -> str:

        enc = [] 
        
        for string in strs:
            templen = len(string)
            enc.append(str(templen))
            enc.append("#")
            enc.append(string)

        return "".join(enc)

    def decode(self, s: str) -> List[str]:

        res = []
        i=0

        while i < len(s):
            j = i
            while s[j] != "#":
                j+=1
            temp = int(s[i:j])
            res.append(s[j+1:j+temp+1])
            i = j+1+temp

        return res
    




