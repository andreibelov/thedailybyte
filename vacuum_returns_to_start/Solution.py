class Solution(object):
    def vacuum_returns_to_start(self, moves: str):
        """
        Given a string representing the sequence of moves a robot vacuum makes,
        return whether vacuum will return to its original position.
        The string will only contain L, R, U, and D characters
        """
        coord = [0, 0]
        for move in moves:
            match move:
                case 'U':
                    coord[1] += 1
                case 'D':
                    coord[1] -= 1
                case 'L':
                    coord[0] -= 1
                case 'R':
                    coord[0] += 1
        return True if coord[0] == 0 and coord[1] == 0 else False
        return (moves.count('U') == moves.count('D')
                and moves.count('L') == moves.count('R'))

def main():
    sol = Solution()
    for test in [
        ("LR", True),
        ("URURD", False),
        ("RUULLDRD", True),
    ]:
        print("Pass" if test[1] == sol.vacuum_returns_to_start(test[0]) else "Fail")

if __name__ == "__main__":
    main()