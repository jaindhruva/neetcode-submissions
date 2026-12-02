class Solution:
    def checkValidString(self, s: str) -> bool:
        n = len(s)
        # right to left 
        opens = closes = stars = 0
        for i in range(n-1,-1,-1):
            if s[i]==')':
                closes += 1
            elif s[i]=='(':
                opens += 1
            elif s[i]=='*':
                stars += 1
            
            # look for too many opens
            if opens - (closes + stars)  > 0:
                return False
            

        # left to right
        opens = closes = stars = 0
        for i in range(n):
            if s[i]==')':
                closes += 1
            elif s[i]=='(':
                opens += 1
            elif s[i]=='*':
                stars += 1

            # look for too many closes
            if closes - (opens + stars)  > 0:
                return False
        
        return True


        