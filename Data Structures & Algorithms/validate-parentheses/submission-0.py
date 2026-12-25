class Solution:
    def isValid(self, s: str) -> bool:
        map = {
            "{": "}",
            "(": ")",
            "[": "]"
        }

        stack = []

        for bracket in s:                                  # for, not while
            if bracket in map:
                stack.append(bracket)
            else:
                if not stack:                              # new: nothing to match
                    return False
                if bracket == "}" and stack[-1] == "{":
                    stack.pop()
                elif bracket == ")" and stack[-1] == "(":  # elif
                    stack.pop()
                elif bracket == "]" and stack[-1] == "[":  # elif, typo fixed
                    stack.pop()
                else:                                      # new: wrong type
                    return False

        if len(stack) == 0:                                # empty means all matched
            return True
        else:
            return False