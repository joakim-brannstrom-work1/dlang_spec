# Contract Programming

Contracts specify conditions that must hold true at certain points during execution. If a contract fails, the program has entered an undefined state.

## Overview

D supports three forms of contracts:

1. **Preconditions** (`in`): Conditions checked at function entry
2. **Postconditions** (`out`): Conditions checked at function exit
3. **Invariants**: Conditions checked on class/struct instances

## Preconditions (`in`)

Specify requirements that callers must satisfy:

```d
int divide(int a, int b)
in {
    assert(b != 0, "divisor must not be zero");
}
body {
    return a / b;
}
```

## Postconditions (`out`)

Specify guarantees the function provides upon return:

```d
int divide(int a, int b)
out (result; result >= 0);  // result is the return value
body {
    return a / b;
}
```

## Invariants

- **Class invariants**: Checked at constructor exit and around public method calls
- **Struct invariants**: Checked similarly for struct instances

## Execution Order

When a public method is called, contracts execute in this order:

1. Preconditions
2. Class/struct invariants
3. Function body
4. Class/struct invariants
5. Postconditions

## Notes

- Contracts are typically enabled/disabled via compiler switches
- Contract failures usually result in exceptions or program termination
- Use `assert` expressions within contracts (see `AssertExpression`)
