class Solution(object):
    def is_palindrome(self, s: str):
        """
            Given a string, return whether or not it forms a palindrome
            ignoring case and non-alphabetical characters.
        :param s:
        :return:
        """
        half = len(s) / 2
        left = 0
        right = len(s) - 1
        while left < half < right:
            if not s[left].isalpha():
                left += 1
                continue
            if not s[right].isalpha():
                right -= 1
                continue
            if s[left].upper() != s[right].upper():
                return False
            left += 1
            right -= 1
        return True

def main():
    sol = Solution()
    for s in ["papa", "mama", "level", "radar", "tatTarratTat"]:
        print(sol.is_palindrome(s))

if __name__ == "__main__":
    main()