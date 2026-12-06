class Solution:
    def reverseVowels(self, s: str) -> str:
        vovels="aeiouAEIOU"
        new_vov=""  #"AeeI"

        string=''
        count=0
        for i in range(len(s)-1,-1,-1):
            if s[i] in vovels:
                new_vov+=s[i]
        for i in s:
            if i in vovels:
                string=string+new_vov[count]
                count+=1
            else:
                string=string+i
        return string
            



        