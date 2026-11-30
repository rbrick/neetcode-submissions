class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        cases = []
        stack = []
        def backtrack(open_paren:int,close_paren:int):
            if open_paren == close_paren == n: 
                cases.append("".join(stack))
                return
            # we can still add a parenthese
            if open_paren < n:
                stack.append("(")
                # allow for the recursion to progress all the way through
                backtrack(open_paren+1, close_paren) 
                stack.pop() # then reset the state
            # try appending a close
            if close_paren < open_paren:
                # needs closing
                stack.append(")")
                backtrack(open_paren, close_paren+1)
                stack.pop()
        
        backtrack(0, 0)

        return cases
