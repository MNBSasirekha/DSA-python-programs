s = "0P"
def palindrome(s):
    st=""
    for i in range(len(s)):
        if s[i].isalpha():
            st+=s[i] 
    st=st.lower()
    print(st)
    if st:
        if len(st)==1:
            return False
        for i in range(len(st)):
            if st[i]!=st[len(st)-i-1]:
                return False
    return True
print(palindrome(s))


