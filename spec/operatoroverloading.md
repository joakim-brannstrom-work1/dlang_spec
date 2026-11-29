# Operator Overloading

Operator overloading is accomplished by rewriting operators whose operands are class or struct objects into calls to specially named members. No additional syntax is used.

## Unary Operators

| Operator | Rewrite |
|----------|---------|
| `-e` | `e.opUnary!("-")()` |
| `+e` | `e.opUnary!("+")()` |
| `~e` | `e.opUnary!("~")()` |
| `*e` | `e.opUnary!("*")()` |
| `++e` | `e.opUnary!("++")()` |
| `--e` | `e.opUnary!("--")()` |

For example, to overload the `-` (negation) operator for struct S:

```d
struct S
{
    int m;

    int opUnary(string s)() if (s == "-")
    {
        return -m;
    }
}

void main()
{
    S s = {2};
    assert(-s == -2);
}
```

**Note:** `opUnary` can also be declared using a template parameter specialization:

```d
int opUnary(string s : "-")()
```

## Postincrement and Postdecrement Operators

`e++` and `e--` are not directly overloadable, but are rewritten in terms of the prefix operators:

| Operator | Rewrite |
|----------|---------|
| `e--` | `(auto t = e, e.opUnary!"--", t)` |
| `e++` | `(auto t = e, e.opUnary!"++", t)` |

## Index Unary Operators

Indexing can be overloaded. A unary operation on an index expression can also be overloaded independently:

| Operator | Rewrite |
|----------|---------|
| `-a[b]` | `a.opIndexUnary!("-")(b)` |
| `+a[b]` | `a.opIndexUnary!("+")(b)` |
| `~a[b]` | `a.opIndexUnary!("~")(b)` |
| `*a[b]` | `a.opIndexUnary!("*")(b)` |
| `++a[b]` | `a.opIndexUnary!("++")(b)` |
| `--a[b]` | `a.opIndexUnary!("--")(b)` |

```d
struct S
{
    private int[] a;

    void opIndexUnary(string s: "++")(size_t i) { ++a[i]; }
}

S s = {[4]};
++s[0];
assert(s.a[0] == 5);
```

## Slice Unary Operators

Slicing can be overloaded. A unary operation on a slice can also be overloaded independently. `opIndexUnary` is defined either with no function arguments for a full slice, or with two arguments for the start and end indices of the slice.

| Operator | Rewrite |
|----------|---------|
| `-a[i..j]` | `a.opIndexUnary!("-")(a.opSlice(i, j))` |
| `+a[i..j]` | `a.opIndexUnary!("+")(a.opSlice(i, j))` |
| `~a[i..j]` | `a.opIndexUnary!("~")(a.opSlice(i, j))` |
| `*a[i..j]` | `a.opIndexUnary!("*")(a.opSlice(i, j))` |
| `++a[i..j]` | `a.opIndexUnary!("++")(a.opSlice(i, j))` |
| `--a[i..j]` | `a.opIndexUnary!("--")(a.opSlice(i, j))` |
| `-a[]` | `a.opIndexUnary!("-")()` |
| `+a[]` | `a.opIndexUnary!("+")()` |
| `~a[]` | `a.opIndexUnary!("~")()` |
| `*a[]` | `a.opIndexUnary!("*")()` |
| `++a[]` | `a.opIndexUnary!("++")()` |
| `--a[]` | `a.opIndexUnary!("--")()` |

```d
struct S
{
    private int[] a;

    void opIndexUnary(string s: "--")() { --a[]; }
}

S s = {[1, 2]};
--s[];
assert(s.a == [0, 1]);
```

**Note:** For backward compatibility, if the above rewrites fail to compile and `opSliceUnary` is defined, then the rewrites `a.opSliceUnary!(op)(i, j)` and `a.opSliceUnary!(op)` are tried instead.

## Cast Operators

To define how one type can be cast to another, define the `opCast` template method:

| Operator | Rewrite |
|----------|---------|
| `cast(type) e` | `e.opCast!(type)()` |

`opCast` is only ever used with an explicit `cast` expression, except in the case of boolean operations.

```d
struct S
{
    void* mem;

    bool opCast(T)()
    if (is(T == bool)) => mem !is null;
}

S s = S(new int);
auto b = cast(bool) s;
assert(b);
//b = s; // error
```

If the return type of `opCast` differs from the *type* parameter of the `cast`, then the result is implicitly converted to *type*.

## Boolean Operators

Notably absent from the list of overloaded unary operators is the `!` logical negation operator. More obscurely absent is a unary operator to convert to a `bool` result. Instead, for structs these are covered by a rewrite to:

```d
opCast!(bool)(e)
```

So:

```d
if (e)   =>  if (e.opCast!(bool))
if (!e)  =>  if (!e.opCast!(bool))
```

This only happens for instances of structs. Class references are converted to `bool` by checking to see if the class reference is null or not.

## Binary Operators

The following binary operators are overloadable:

| + | - | * | / | % | ^^ | & |
|---|---|---|---|---|---|---|
| \| | ^ | << | >> | >>> | ~ | in |

## Compound Assignment Operators

Compound assignment operators are rewritten in terms of their binary counterparts:

| Operator | Rewrite |
|----------|---------|
| `e1 += e2` | `e1 = e1 + e2` |
| `e1 -= e2` | `e1 = e1 - e2` |
| `e1 *= e2` | `e1 = e1 * e2` |
| `e1 /= e2` | `e1 = e1 / e2` |
| `e1 %= e2` | `e1 = e1 % e2` |
| `e1 ^^= e2` | `e1 = e1 ^^ e2` |
| `e1 &= e2` | `e1 = e1 & e2` |
| `e1 \|= e2` | `e1 = e1 \| e2` |
| `e1 ^= e2` | `e1 = e1 ^ e2` |
| `e1 <<= e2` | `e1 = e1 << e2` |
| `e1 >>= e2` | `e1 = e1 >> e2` |
| `e1 >>>= e2` | `e1 = e1 >>> e2` |
| `e1 ~= e2` | `e1 = e1 ~ e2` |

## Indexing Operators

| Operator | Rewrite |
|----------|---------|
| `a[b]` | `a.opIndex(b)` |
| `a[b1, b2, ... bn]` | `a.opIndex(b1, b2, ... bn)` |
| `a[b] = e` | `a.opIndexAssign(e, b)` |
| `a[b1, b2, ... bn] = e` | `a.opIndexAssign(e, b1, b2, ... bn)` |

## Slicing Operators

| Operator | Rewrite |
|----------|---------|
| `a[i..j]` | `a.opSlice(i, j)` |
| `a[i..j] = e` | `a.opSliceAssign(e, i, j)` |
| `a[]` | `a.opSlice()` |
| `a[] = e` | `a.opSliceAssign(e)` |

## Comparison Operators

| Operator | Rewrite |
|----------|---------|
| `e1 < e2` | `e1.opCmp(e2) < 0` |
| `e1 <= e2` | `e1.opCmp(e2) <= 0` |
| `e1 > e2` | `e1.opCmp(e2) > 0` |
| `e1 >= e2` | `e1.opCmp(e2) >= 0` |
| `e1 == e2` | `e1.opEquals(e2)` |
| `e1 != e2` | `!e1.opEquals(e2)` |

## Hash Operator

| Operator | Rewrite |
|----------|---------|
| `e.toHash` | `e.opCmp.toHash()` |

## Function Call Operator

| Operator | Rewrite |
|----------|---------|
| `e(args)` | `e.opCall(args)` |

## Best Practices

1. Use `opUnary` for unary operators with string template parameter
2. Use `opBinary` or `opBinaryRight` for binary operators
3. Use `opIndex` and `opIndexAssign` for indexing
4. Use `opSlice` and `opSliceAssign` for slicing
5. Use `opCmp` for comparison operators
6. Use `opEquals` for equality comparison
7. Use `opCall` to make objects callable like functions
8. Use `opCast` for custom type conversions
9. Use `opDispatch` for forwarding method calls
10. Follow the principle of least surprise when overloading operators
