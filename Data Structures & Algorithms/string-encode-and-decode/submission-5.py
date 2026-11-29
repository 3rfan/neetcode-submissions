# Goal: encode list of strings to str and decode the other way around
# 
# Questions: 
# - input validation? -> yes
# - strings inside list of strings -> valid ascii characters? -> yes
# 
# Initial plan:
# - encode: loop over stringList, concatenate all of the strings with a separator "-"
# - decode: split the input string based on separator
# - Time encode: O(n)
# - Space encode: O(n)
# - Time decode: O(n)
# - Space decode: O(s), s = half of the length of encodedstring
#
# plan above is not valid, since the input strings can be any ascii character, my combination could very well aslo just show up as one of the strings.
#
# Optimized plan:
# - encode: prepend every string with its length and a specific character
# - decode: 2 pointers, iterate over encoded string, through left pointer:right pionter, we will find the length, then in our result string, we will append encodedstring[j+1:j+1+length]
# - Time: O(n)
# - Space: O(1)

class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for string in strs:
            result += str(len(string)) + "#" + string
        return result

    def decode(self, s: str) -> List[str]:
        result = []
        lengthPointer = 0

        while (lengthPointer < len(s)):
            # move signPointer forward until we find sign
            signPointer = lengthPointer
            while (s[signPointer] != "#"):
                signPointer += 1
            # get the length of next string
            length = int(s[lengthPointer:signPointer])
            # append correct string to resultlist
            result.append(s[signPointer + 1 : signPointer + 1 + length])
            # update our lengthPointer
            lengthPointer = signPointer + 1 + length
        
        return result
            
