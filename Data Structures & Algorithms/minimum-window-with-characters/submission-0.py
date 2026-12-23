from collections import Counter


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(t) > len(s):
            return ""

        need = Counter(t)
        window: dict[str, int] = {}
        have = 0
        required = len(need)

        best_len = float("inf")
        best_bounds = (0, 0)
        left = 0

        for right, ch in enumerate(s):
            window[ch] = window.get(ch, 0) + 1
            if ch in need and window[ch] == need[ch]:
                have += 1

            while have == required:
                window_len = right - left + 1
                if window_len < best_len:
                    best_len = window_len
                    best_bounds = (left, right)

                left_ch = s[left]
                window[left_ch] -= 1
                if left_ch in need and window[left_ch] < need[left_ch]:
                    have -= 1
                left += 1

        if best_len == float("inf"):
            return ""
        start, end = best_bounds
        return s[start : end + 1]