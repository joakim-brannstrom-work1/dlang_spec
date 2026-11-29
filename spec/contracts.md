# Contract Programming

Contracts enable specifying conditions that must hold true when the flow
of runtime execution reaches the contract. If a contract is not true,
then the program is assumed to have entered an undefined state.

**Rationale:**

Building contract support into the language provides:

1.  a consistent look and feel for the contracts
2.  tool support
3.  the implementation can generate better code using information
    gathered from the contracts
4.  easier management and enforcement of contracts
5.  handling of contract inheritance

<img src="../images/d4.gif" style="max-width:100%" data-border="0"
alt="Contracts make D bug resistant" />

## Assert Contract

See [*AssertExpression*](../spec/expression.html#AssertExpression).

## Pre and Post Contracts

See:

- [`in`
  contracts](../spec/function.html#preconditions).
- [`out`
  contracts](../spec/function.html#postconditions).

## Invariants

See [Struct Invariants](../spec/struct.html#Invariant) and [Class
Invariants](../spec/class.html#invariants).

## References

- [Contracts Reading
  List](https://web.archive.org/web/20080919174640/http://people.cs.uchicago.edu/~robby/contract-reading-list/)
- [Adding Contracts to
  Java](http://jan.newmarch.name/java/contracts/paper-long.html)
