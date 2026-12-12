class Solution(object):
    def strongPasswordCheckerII(self, password):
        """
        :type password: str
        :rtype: bool
        """
        lower=False
        upper=False
        digit=False
        spch=False
        
        n=len(password)
        if n<8:
            return False
        for i in range(n):
            if password[i].islower():
                lower=True
            elif password[i].isupper():
                upper=True
            elif password[i].isdigit():
                digit=True
            elif password[i] in "!@#$%^&*()-+":
                spch=True
            if i<n-1:
                if password[i]==password[i+1]:
                    return False
        return lower and upper and digit and spch
           