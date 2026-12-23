class Solution(object):
    def add_binary(self, a: str, b: str):
        """
        Given two binary strings (strings containing only 1s and 0s)
         return their sum (also as a binary string).
        """

        first = int(a, 2)
        second = int(b, 2)

        return "{0:b}".format(first + second)


def main():
    sol = Solution()
    for test in [
        ("100", "1", "101"),
        ("11", "1", "100"),
        ("1", "0", "1"),
    ]:
        binary = sol.add_binary(test[0], test[1])
        # print("{} + {} = {}; expected: {}".format(test[0], test[1], binary, test[2]))
        print("Pass" if test[2] == binary else "Fail")


if __name__ == "__main__":
    main()
