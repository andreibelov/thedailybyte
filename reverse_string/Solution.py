import grapheme
class Solution(object):
    @staticmethod
    # string[start:stop:step]
    def _reverse_normal(s):
        return s[::-1]

    @staticmethod
    def _reverse_verbose(s):
        # reversed() produces a reverse iterator, leaves input unchanged
        # equivalent result, but a bit slower and more verbose than slices
        return "".join(reversed(s))

    @staticmethod
    def _reverse_as_list(s):
        # create and mutates a list
        lst = list(s)
        lst.reverse()
        return "".join(lst)

    @staticmethod
    def _reverse_as_list_grapheme(s):
        # reverse by user-perceived character
        return "".join(list(grapheme.graphemes(s))[::-1])

    def reverse(self, s):
        """
            Given a string, reverse all of its characters
             https://stackoverflow.com/questions/931092/how-do-i-reverse-a-string-in-python
        :param s:
        :return: the resulting reversed string
        """
        return self._reverse_as_list(s)

def main():
    sol = Solution()
    for s in ["papa"]:
        print(sol.reverse(s))

if __name__ == "__main__":
    main()