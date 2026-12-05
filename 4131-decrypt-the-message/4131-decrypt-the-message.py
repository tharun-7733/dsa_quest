class Solution:
    def decryptMessage(self, s: str) -> str:
        steps = []
        
        for i, c in enumerate(s):
            cur = ''
            
            if c == '#':
                for j in range(i + 1, len(s)):
                    if s[j].isnumeric():
                        cur += s[j]
                    else:
                        break
                    
            if len(cur) != 0:
                steps.append(int(cur))

        letters = string.ascii_lowercase
        map = {ch: idx for idx, ch in enumerate(string.ascii_lowercase)}
        
        ans = ""
        j = 0
        for i, c in enumerate(s):
            if 'a' <= c <= 'z':
               ans += chr((map[c] - int(steps[j])) % 26 + 97)
            elif c == '#':
                j += 1
            elif c == " ":
                ans += " "
            else:
                pass

        return ans