"""
UNIT 4 - Expression Conversion: Infix to Postfix
====================================================
NOT covered in your uploaded files -- added here to complete the
syllabus line "Expression Evaluation and Conversion".

THREE NOTATIONS:
    Infix   : operator BETWEEN operands   -> A + B          (how humans write it)
    Prefix  : operator BEFORE operands    -> + A B           (Polish notation)
    Postfix : operator AFTER operands     -> A B +           (Reverse Polish notation)

Computers evaluate postfix/prefix far more easily than infix -- no
brackets or precedence rules are needed AT EVALUATION TIME (see
postfix_evaluation_and_balanced_parens.py). This file handles the
CONVERSION step: infix -> postfix, using a Stack.
"""


PRECEDENCE = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
RIGHT_ASSOCIATIVE = {'^'}       # exponent groups right-to-left; the rest left-to-right


def infix_to_postfix(expression):
    """
    Shunting-Yard style algorithm using a Stack.

    Time Complexity : O(n) -- each token pushed/popped at most once
    Space Complexity: O(n) -- for the stack and the output
    """
    stack = []
    output = []
    tokens = expression.split()

    for token in tokens:
        if token.isalnum():                      # operand (letter or number)
            output.append(token)

        elif token == '(':
            stack.append(token)

        elif token == ')':
            while stack and stack[-1] != '(':
                output.append(stack.pop())
            stack.pop()                            # discard the matching '('

        else:                                      # operator
            while (stack and stack[-1] != '(' and
                   (PRECEDENCE.get(stack[-1], 0) > PRECEDENCE.get(token, 0) or
                    (PRECEDENCE.get(stack[-1], 0) == PRECEDENCE.get(token, 0) and
                     token not in RIGHT_ASSOCIATIVE))):
                output.append(stack.pop())
            stack.append(token)

    while stack:                                    # pop any remaining operators
        output.append(stack.pop())

    return ' '.join(output)


def infix_to_postfix_with_trace(expression):
    """Same algorithm, but prints every step -- exactly what an exam
    'show your work' trace table looks like."""
    stack = []
    output = []
    tokens = expression.split()

    print(f"  {'Token':<8}{'Action':<45}{'Stack':<15}{'Output'}")
    for token in tokens:
        if token.isalnum():
            output.append(token)
            action = "Operand -> output"

        elif token == '(':
            stack.append(token)
            action = "Push '('"

        elif token == ')':
            while stack and stack[-1] != '(':
                output.append(stack.pop())
            stack.pop()
            action = "Pop to output until '('"

        else:
            popped = []
            while (stack and stack[-1] != '(' and
                   (PRECEDENCE.get(stack[-1], 0) > PRECEDENCE.get(token, 0) or
                    (PRECEDENCE.get(stack[-1], 0) == PRECEDENCE.get(token, 0) and
                     token not in RIGHT_ASSOCIATIVE))):
                popped.append(stack.pop())
            output.extend(popped)
            stack.append(token)
            action = f"Pop {popped} (if any), push '{token}'" if popped else f"Push '{token}'"

        print(f"  {token:<8}{action:<45}{str(stack):<15}{' '.join(output)}")

    while stack:
        output.append(stack.pop())

    print(f"  {'end':<8}{'Pop remaining operators':<45}{'[]':<15}{' '.join(output)}")
    return ' '.join(output)


if __name__ == "__main__":
    examples = [
        "A + B * C",
        "( A + B ) * ( C - D )",
        "A + B ^ C * D - E",
    ]

    print("Quick conversions:")
    for expr in examples:
        print(f"  infix:   {expr}")
        print(f"  postfix: {infix_to_postfix(expr)}\n")

    print("Traced conversion of 'A + B * C - D':")
    infix_to_postfix_with_trace("A + B * C - D")

    print("""

PRECEDENCE & ASSOCIATIVITY REFERENCE
----------------------------------------
Operator     Precedence    Associativity
----------------------------------------
( )          Highest       --
^            3             Right to Left
* , /        2             Left to Right
+ , -        1 (lowest)    Left to Right
----------------------------------------
Higher precedence operators are evaluated FIRST. When precedence
ties, associativity decides the order -- this is why '^' pops OTHER
'^' operators only when checking equal precedence would normally
force a pop (see RIGHT_ASSOCIATIVE in the code above).
""")
