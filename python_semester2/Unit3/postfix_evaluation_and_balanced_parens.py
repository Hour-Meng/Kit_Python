"""
UNIT 4 - Postfix Expression Evaluation
==========================================
Continues from infix_to_postfix.py: once an expression is in postfix
form, a Stack evaluates it in a single left-to-right pass -- no
brackets, no precedence rules needed at all.

RULE: scan left to right.
    - See an OPERAND  -> push it
    - See an OPERATOR -> pop TWO operands, apply the operator, push
                          the result back
    At the end, exactly ONE value remains on the stack -- the answer.
"""


def evaluate_postfix(expression):
    """
    Time Complexity : O(n)
    Space Complexity: O(n)
    """
    stack = []
    for token in expression.split():
        if token.lstrip('-').isdigit():          # handles negative numbers too
            stack.append(int(token))
        else:
            b = stack.pop()                        # SECOND operand popped first
            a = stack.pop()
            if token == '+':
                stack.append(a + b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
            elif token == '/':
                stack.append(a / b)
            elif token == '^':
                stack.append(a ** b)
    return stack.pop()


def evaluate_postfix_with_trace(expression):
    stack = []
    print(f"  {'Token':<8}{'Action':<30}{'Stack'}")
    for token in expression.split():
        if token.lstrip('-').isdigit():
            stack.append(int(token))
            action = "Push operand"
        else:
            b = stack.pop()
            a = stack.pop()
            if token == '+': result = a + b
            elif token == '-': result = a - b
            elif token == '*': result = a * b
            elif token == '/': result = a / b
            elif token == '^': result = a ** b
            stack.append(result)
            action = f"Pop {b}, {a} -> {a}{token}{b}={result} -> push"
        print(f"  {token:<8}{action:<30}{stack}")
    print(f"\n  Final result = {stack[-1]}")
    return stack[-1]


# =======================================================================
# BONUS: Balanced Parentheses -- a related stack-based expression check
# (also covered in stack_applications_and_analysis.py; included here
# too since your syllabus groups it under "Expression Evaluation")
# =======================================================================
def is_balanced(expression):
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    for ch in expression:
        if ch in '([{':
            stack.append(ch)
        elif ch in ')]}':
            if not stack or stack.pop() != pairs[ch]:
                return False
    return len(stack) == 0


if __name__ == "__main__":
    print("Quick evaluations:")
    for expr in ["5 3 4 * +", "6 2 3 + - 4 *", "2 3 ^"]:
        print(f"  {expr}  =  {evaluate_postfix(expr)}")

    print("\nTraced evaluation of '5 3 4 * + 2 -'  (equivalent to 5 + 3*4 - 2):")
    evaluate_postfix_with_trace("5 3 4 * + 2 -")

    print("\nBalanced parentheses checks:")
    for expr in ["{[A+(B*C)]}", "([A+B)]", "(A+B"]:
        print(f"  is_balanced({expr!r}) -> {is_balanced(expr)}")

    print("""

COMMON MISTAKE -- operand order for '-' and '/'
----------------------------------------------------
When you pop two operands, the SECOND one popped is the FIRST
operand in the original expression:

    b = stack.pop()     # this was pushed SECOND (comes second in expr)
    a = stack.pop()     # this was pushed FIRST  (comes first in expr)
    result = a - b       # NOT b - a !

Getting this backwards is the #1 postfix-evaluation exam mistake.
""")
