# Goal: return if s2 contains a permutation of s1 (true/false)
#   permutation = containing the exact same letters but in a different order
#   permutation: abc -> bac, acb, bca
#
# Questions:
# - input validation needed? -> No
# 
# Initial plan:
# - bruteforce: check each substring of s2 of length k, where k = len(s1), if exact same letters -> return true
# - use hashmap for bruteforce
# - Time: O(n * k)
# - Space: O(1)
#
# Optimized plan:
# - sliding window of size k
# - keep a hashmap of current_chars
# - whenever we move our window:
#   - remove leaving char
#   - add incoming char
#   - if current_chars hashset contains all of s1 chars, return true
# - Time: O(n)
# - Space: O(10000) = O(1)

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)
        left = 0
        right = k - 1

        # instantiate and populate s1 map
        s1_map: dict[str, int] = {}
        for s1_char in s1:
            s1_map[s1_char] = s1_map.get(s1_char, 0) + 1
        
        # populate initial window chars
        current_chars: dict[str, int] = {}
        for char in s2[:right + 1]:
            current_chars[char] = current_chars.get(char, 0) + 1
        
        # move our window and check for permutation
        while (right < len(s2) - 1):
            # check if our maps are the same
            if s1_map == current_chars:
                return True
            
            # update our current_chars map by moving left pointer
            current_chars[s2[left]] -= 1
            # deleting stale entry to ensure hashmaps can be compared properly
            if current_chars[s2[left]] == 0:
                del current_chars[s2[left]]
            left += 1
            
            # update our current_chars map by moving right pointer
            right += 1
            current_chars[s2[right]] = current_chars.get(s2[right], 0) + 1
        
        # check final window situation on last iteration
        return s1_map == current_chars