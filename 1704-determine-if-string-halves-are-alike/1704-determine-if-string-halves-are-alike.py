class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        vowels = ['a', 'e', 'i', 'o', 'u']
        ss = s.lower()
        i = 0
        j = (len(ss)//2)
        l = 0
        r = 0
        while((i < (len(ss)//2)) and (j < len(ss))):
            if ss[i] in vowels:
                l = l + 1
            if ss[j] in vowels:
                r = r + 1
            
            i = i + 1
            j = j + 1


        if(l == r):
            return True
        else:
            return False