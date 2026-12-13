# Goal: find longest streak of repeating characters, while allowed to replace k chars
#
# Questions:
# - 1 <= s.length <= 100.000
# - input validation? => no
# - 0 <= k <= s.length
# 
# Scenario:
# - s = XXYXXBYY, k = 2 -> return 6
#
# Initial plan:
# - use a sliding window, with dynamic sizing
# - going through the input list once
# - expand a window starting at size 1
#   - as long as window is valid, expand it
#   - else, shrink window from the left
# - keep a hashmap for frequency of chars
# - window valid? -> length of window - highest freq item = amount of  replacements needed
#   - if thats <= k then its valid
#   - if not then we shrink window from the left until it is valid again

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        char_counts: dict[str, int] = {}
        longest_repeating = 0
        max_freq = 0

        left = 0

        for right in range(len(s)):
            # update our char_counts map
            char_counts[s[right]] = char_counts.get(s[right], 0) + 1
            # update max freq item
            max_freq = max(max_freq, char_counts[s[right]])

            # check validity of window
            if ((right - left + 1) - max_freq > k):
                # window is invalid
                # need to shrink it from the left by 1
                char_counts[s[left]] -= 1
                left += 1

            # update longest_repeating
            longest_repeating = max(longest_repeating, right - left + 1)

        return longest_repeating

# we shrink our window by a single position with if, instead of
# shrinking it with while (till it becomes valid again), because
# we only care about finding a window strictly longer than our current longest_repeating
#   by shrinking only with 1 position, we lock our invalid window at our longest length until a longer streak allows it to grow to longest_repeating + 1 etc.