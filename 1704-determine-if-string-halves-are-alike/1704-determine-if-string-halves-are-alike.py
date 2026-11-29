class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        vowels = ['a', 'e', 'i', 'o', 'u']
        ss = s.lower()
        
        count = 0

        for i in range(0, len(ss)//2):
            if ss[i] in vowels:
                count += 1
            i += 1

        for j in range(len(ss)//2, len(ss)):
            if ss[j] in vowels:
                count -= 1
            j += 1
        
        return count == 0