# Operator Overloading

Operator overloading is accomplished by rewriting operators whose
operands are class or struct objects into calls to specially named
members. No additional syntax is used.

## Unary Operator Overloading

Overloadable Unary Operators

***op***

***rewrite***

`-`*e*

*e*`.opUnary!("-")()`

`+`*e*

*e*`.opUnary!("+")()`

`~`*e*

*e*`.opUnary!("~")()`

`*`*e*

*e*`.opUnary!("*")()`

`++`*e*

*e*`.opUnary!("++")()`

`--`*e*

*e*`.opUnary!("--")()`

For example, in order to overload the
`-` (negation)
operator for struct S, and no other operator:

``` d_code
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

**Note:** *opUnary* above can also be declared using a template
parameter specialization:

``` d_code
    int opUnary(string s : "-")()
```

### Postincrement <em>e</em>`++` and Postdecrement <em>e</em>`--` Operators

These are not directly overloadable, but instead are rewritten in terms
of the ++*e* and --*e* prefix operators:

| ***op***                                                          | ***rewrite***                                                                                                                                                                                                                                                                       |
|-------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| *e*`--` | `(auto t =` *e*`,`*e*`.opUnary!"--"``, t)` |
| *e*`++` | `(auto t =` *e*`,`*e*`.opUnary!"++"``, t)` |

Postfix Operator Rewrites

### Overloading Index Unary Operators

Indexing can be [overloaded](#array). A unary operation on an index
expression can also be overloaded independently. This works for
multidimensional indexing.

| ***op***                                                                                                                                                                                                                                           | ***rewrite***                                                                                                                                                                                          |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `-`*a*`[`*b*<sub>1</sub>, *b*<sub>2</sub>, ... *b*<sub>n</sub>`]`  | *a*`.opIndexUnary!("-")(`*b*<sub>1</sub>, *b*<sub>2</sub>, ... *b*<sub>n</sub>`)`  |
| `+`*a*`[`*b*<sub>1</sub>, *b*<sub>2</sub>, ... *b*<sub>n</sub>`]`  | *a*`.opIndexUnary!("+")(`*b*<sub>1</sub>, *b*<sub>2</sub>, ... *b*<sub>n</sub>`)`  |
| `~`*a*`[`*b*<sub>1</sub>, *b*<sub>2</sub>, ... *b*<sub>n</sub>`]`  | *a*`.opIndexUnary!("~")(`*b*<sub>1</sub>, *b*<sub>2</sub>, ... *b*<sub>n</sub>`)`  |
| `*`*a*`[`*b*<sub>1</sub>, *b*<sub>2</sub>, ... *b*<sub>n</sub>`]` | *a*`.opIndexUnary!("*")(`*b*<sub>1</sub>, *b*<sub>2</sub>, ... *b*<sub>n</sub>`)` |
| `++`*a*`[`*b*<sub>1</sub>, *b*<sub>2</sub>, ... *b*<sub>n</sub>`]` | *a*`.opIndexUnary!("++")(`*b*<sub>1</sub>, *b*<sub>2</sub>, ... *b*<sub>n</sub>`)` |
| `--`*a*`[`*b*<sub>1</sub>, *b*<sub>2</sub>, ... *b*<sub>n</sub>`]` | *a*`.opIndexUnary!("--")(`*b*<sub>1</sub>, *b*<sub>2</sub>, ... *b*<sub>n</sub>`)` |

Overloadable Index Unary Operators

``` d_code
struct S
{
    private int[] a;

    void opIndexUnary(string s: "++")(size_t i) { ++a[i]; }
}

S s = {[4]};
++s[0];
assert(s.a[0] == 5);
```

### Overloading Slice Unary Operators

Slicing can be [overloaded](#slice). A unary operation on a slice can
also be overloaded independently.
`opIndexUnary`
is defined either with no function arguments for a full slice, or with
two arguments for the start and end indices of the slice.

Overloadable Slice Unary Operators

***op***

***rewrite***

`-`*a*`[`*i*..*j*`]`

*a*`.opIndexUnary!("-")(`*a*`.opSlice(`*i*,
*j*`))`

`+`*a*`[`*i*..*j*`]`

*a*`.opIndexUnary!("+")(`*a*`.opSlice(`*i*,
*j*`))`

`~`*a*`[`*i*..*j*`]`

*a*`.opIndexUnary!("~")(`*a*`.opSlice(`*i*,
*j*`))`

`*`*a*`[`*i*..*j*`]`

*a*`.opIndexUnary!("*")(`*a*`.opSlice(`*i*,
*j*`))`

`++`*a*`[`*i*..*j*`]`

*a*`.opIndexUnary!("++")(`*a*`.opSlice(`*i*,
*j*`))`

`--`*a*`[`*i*..*j*`]`

*a*`.opIndexUnary!("--")(`*a*`.opSlice(`*i*,
*j*`))`

`-`*a*`[ ]`

*a*`.opIndexUnary!("-")()`

`+`*a*`[ ]`

*a*`.opIndexUnary!("+")()`

`~`*a*`[ ]`

*a*`.opIndexUnary!("~")()`

`*`*a*`[ ]`

*a*`.opIndexUnary!("*")()`

`++`*a*`[ ]`

*a*`.opIndexUnary!("++")()`

`--`*a*`[ ]`

*a*`.opIndexUnary!("--")()`

``` d_code
struct S
{
    private int[] a;

    void opIndexUnary(string s: "--")() { --a[]; }
}

S s = {[1, 2]};
--s[];
assert(s.a == [0, 1]);
```

**Note:** For backward compatibility, if the above rewrites fail to
compile and
`opSliceUnary`
is defined, then the rewrites
`a.opSliceUnary!(op)(i, j)` and
`a.opSliceUnary!(op)`
are tried instead, respectively.

## Cast Operator Overloading

To define how one type can be cast to another, define the
`opCast`
template method, which is used as follows:

| ***op***                                                                                                                                 | ***rewrite***                                                                                                                                 |
|------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| `cast(`*type*`)` *e* | *e*`.opCast!(`*type*`)()` |

Cast Operators

Note that
`opCast` is
only ever used with an explicit
`cast`
expression, except in the case of boolean operations (see next section).

``` d_code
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

If the return type of
`opCast`
differs from the *type* parameter of the
`cast`, then
the result is implicitly converted to *type*.

### Boolean Operations

Notably absent from the list of overloaded unary operators is the
`!` logical
negation operator. More obscurely absent is a unary operator to convert
to a `bool`
result. Instead, for structs these are covered by a rewrite to:

``` d_code
opCast!(bool)(e)
```

So,

``` d_code
if (e)   =>  if (e.opCast!(bool))
if (!e)  =>  if (!e.opCast!(bool))
```

and similarly for other boolean conditional expressions and [logical
operators](../spec/expression.html#logical_expressions) used on the
struct instance.

This only happens, however, for instances of structs. Class references
are converted to
`bool` by
checking to see if the class reference is null or not.

## Binary Operator Overloading

The following binary operators are overloadable:

|                                                                |                                                               |                                                                                                                              |                                                                                                                              |                                                                                                                                                                                            |                                                                |                                                                                                        |
|----------------------------------------------------------------|---------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|
| `+`  | `-` | `*`                                                               | `/`                                                                | `%`                                                                                                                              | `^^` | `&`                                          |
| `|` | `^` | `<``<` | `>``>` | `>``>``>` | `~`  | [`in`](../spec/expression.html#InExpression) |

Overloadable Binary Operators

The expression:

``` d_code
a op b
```

is rewritten as one of:

``` d_code
a.opBinary!("op")(b)
b.opBinaryRight!("op")(a)
```

and the one with the ‘better’ match is selected. It is an error for both
to equally match. Example:

``` d_code
struct S
{
    int[] data;

    // this ~ rhs
    int[] opBinary(string op : "~")(int rhs)
    {
        return data ~ rhs;
    }
    // lhs ~ this
    int[] opBinaryRight(string op : "~")(int lhs)
    {
        return lhs ~ data;
    }
}

void main()
{
    auto s = S([2,3]);
    assert(s ~ 4 == [2,3,4]); // opBinary
    assert(1 ~ s == [1,2,3]); // opBinaryRight
}
```

Operator overloading for a number of operators can be done at the same
time. For example, if only the + or - operators are supported:

``` d_code
T opBinary(string op)(T rhs)
{
    static if (op == "+") return data + rhs.data;
    else static if (op == "-") return data - rhs.data;
    else static assert(0, "Operator " ~ op ~ " not implemented");
}
```

To do them all en masse:

``` d_code
T opBinary(string op)(T rhs)
{
    return mixin("data " ~ op ~ " rhs.data");
}
```

Note that
`opIn` and
`opIn_r` have
been deprecated in favor of
`opBinary!"in"`
and
`opBinaryRight!"in"`
respectively.

## Overloading the Comparison Operators

D allows overloading of the comparison operators
`==`,
`!=`,
`<`,
`<=`,
`>=`,
`>` via two
functions,
`opEquals` and
`opCmp`.

The equality and inequality operators are treated separately from
comparison operators because while practically all user-defined types
can be compared for equality, only a subset of types have a meaningful
ordering. For example, while it makes sense to determine if two RGB
color vectors are equal, it is not meaningful to say that one color is
greater than another, because colors do not have an ordering. Thus, one
would define
`opEquals` for
a `Color`
type, but not
`opCmp`.

Furthermore, even with orderable types, the order relation may not be
linear. For example, one may define an ordering on sets via the subset
relation, such that
`x < y` is
true if `x` is
a (strict) subset of
`y`. If
`x` and
`y` are
disjoint sets, then neither
`x < y` nor
`y < x`
holds, but that does not imply that
`x == y`.
Thus, it is insufficient to determine equality purely based on
`opCmp` alone.
For this reason,
`opCmp` is
only used for the
[*RelExpression*](../spec/RelExpression.html#RelExpression) operators
`<`,
`<=`,
`>=`, and
`>`. The
equality operators
`==` and
`!=` always
employ
`opEquals`
instead.

Therefore, it is the programmer's responsibility to ensure that
`opCmp` and
`opEquals` are
consistent with each other. If
`opEquals` is
not specified for a struct, the compiler provides a [default
version](../spec/expression.html#struct_equality) of it that does
member-wise comparison. If this suffices, one may define only
`opCmp` to
customize the behaviour of the *RelExpression* operators. But if not,
then a custom version of
`opEquals`
should be defined as well, in order to preserve consistent semantics
between the two kinds of comparison operators.

Finally, if a user-defined type is to be used as a key in the built-in
associative arrays, then the programmer must ensure that the semantics
of `opEquals`
and `toHash`
are consistent. If not, the associative array may not work in the
expected manner.

### Overloading `==` and `!=`

Expressions of the form
`a != b` are
rewritten as `!(a == b)`.

Given `a == b`
:

1.  If a and b are both class objects, then the expression is rewritten
    as:

    ``` d_code
    .object.opEquals(a, b)
    ```

    and that function is similar to:

    ``` d_code
    bool opEquals(Object a, Object b)
    {
        if (a is b) return true;
        if (a is null || b is null) return false;
        if (typeid(a) == typeid(b)) return a.opEquals(b);
        return a.opEquals(b) && b.opEquals(a);
    }
    ```

2.  Otherwise the expressions
    `a.opEquals(b)`
    and
    `b.opEquals(a)`
    are tried. If both resolve to the same
    `opEquals`
    function, then the expression is rewritten to be
    `a.opEquals(b)`.

3.  If one is a better match than the other, or one compiles and the
    other does not, the first is selected.

4.  Otherwise, an error results.

If overriding
`Object.opEquals()`
for classes, the class member function should take an
`Object`
parameter and dynamically check that it is a compatible class, e.g.:

``` d_code
class C
{
    int i;

    this(int i) { this.i = i; }

    override bool opEquals(Object o)
    {
        if (auto c = cast(C) o)
            return c.i == i;
        else
            assert(0, __FUNCTION__ ~ ": Cannot compare a " ~ typeid(o).toString);
    }
}

static assert(new C(2) == new C(2));
static assert(new C(2) != new C(3));
```

If structs declare an
`opEquals`
member function for the identity comparison, it could have several
forms, such as:

``` d_code
struct S
{
    // lhs should be mutable object
    bool opEquals(const S s) { ... }        // for r-values (e.g. temporaries)
    bool opEquals(ref const S s) { ... }    // for l-values (e.g. variables)

    // both hand side can be const object
    bool opEquals(const S s) const { ... }  // for r-values (e.g. temporaries)
}
```

Alternatively, declare a single templated
`opEquals`
function with an [auto ref](../spec/template.html#auto-ref-parameters)
parameter:

``` d_code
struct S
{
    // for l-values and r-values,
    // with converting both hand side implicitly to const
    bool opEquals()(auto ref const S s) const { ... }
}
```

**Note:** See [Struct Equality](../spec/expression.html#struct_equality)
for best practices on implementing
`opEquals` for
structs.

### Overloading `&lt;`, `&lt;``=`, `&gt;`, and `&gt;``=`

Class references are first [compared by
reference](../spec/expression.html#class-comparisons). If they refer to
different objects and neither is
`null`, they
are then compared by calling a matching
`opCmp`
method, as for structs.

Struct comparison operations are rewritten as follows:

| **comparison**                                                                                                                                                                              | **rewrite 1**                                                                                                                                                                                        | **rewrite 2**                                                                                                                                                                                        |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `a` `<` `b`  | `a.opCmp(b)` `<` `0`  | `b.opCmp(a)` `>` `0`  |
| `a` `<``= b` | `a.opCmp(b)` `<``= 0` | `b.opCmp(a)` `>``= 0` |
| `a` `>` `b`  | `a.opCmp(b)` `>` `0`  | `b.opCmp(a)` `<` `0`  |
| `a` `>``= b` | `a.opCmp(b)` `>``= 0` | `b.opCmp(a)` `<``= 0` |

Rewriting of comparison operations

Both rewrites are tried. If only one compiles, that one is taken. If
they both resolve to the same function, the first rewrite is done. If
they resolve to different functions, the best matching one is used. If
they both match the same, but are different functions, an ambiguity
error results.

``` d_code
struct B
{
    int opCmp(int)         { return -1; }
    int opCmp(ref const S) { return -1; }
    int opCmp(ref const C) { return -1; }
}

struct S
{
    int opCmp(ref const S) { return 1; }
    int opCmp(ref B)       { return 0; }
}

struct C
{
    int opCmp(ref const B) { return 0; }
}

void main()
{
    S s;
    const S cs;
    B b;
    C c;
    assert(s > s);      // s.opCmp(s) > 0
    assert(!(s < b));   // s.opCmp(b) > 0  - S.opCmp(ref B) is exact match
    assert(!(b < s));   // s.opCmp(b) < 0  - S.opCmp(ref B) is exact match
    assert(b < cs);     // b.opCmp(s) < 0  - B.opCmp(ref const S) is  exact match
    static assert(!__traits(compiles, b < c)); // both C.opCmp and B.opcmp match exactly
}
```

If overriding
`Object.opCmp()`
for classes, the class member function should take an
`Object`
parameter and dynamically check that it is a compatible class for the
comparison (like when overriding
[`opEquals`](#equals)).

``` d_code
class C
{
    override int opCmp(Object o) { ... }
}
```

If structs declare an
`opCmp` member
function, it should have the following form:

``` d_code
struct S
{
    int opCmp(ref const S s) const { ... }
}
```

Note that
`opCmp` is
only used for [*RelExpression*](../spec/expression.html#RelExpression)
operators; expressions like
`a == b`
always use
[`opEquals`](#equals).

For structs, if
`opCmp` is
defined but
`opEquals`
isn't, the compiler will supply [a default
version](../spec/expression.html#struct_equality) of
`opEquals`
that performs member-wise comparison. However, the member-wise
comparison may not be consistent with the user-defined
`opCmp`.

It is up to the programmer to also supply a version of
`opEquals`
when appropriate. Otherwise, a *RelExpression* like
`a <= b` will
behave inconsistently with equalities like
`a == b`.

``` d_code
struct S
{
    int i, j;
    int opCmp(ref const S s) const { return (i > s.i) - (i < s.i); } // ignore j
}

S a = {2, 3};
S b = {2, 1};
S c = {3, 0};
assert(a < c);
assert(a <= b);
assert(!(a < b)); // opCmp ignores j
assert(a != b);   // generated opEquals tests both i and j members
```

**Best Practices:** Using
`(i > s.i) - (i < s.i)` instead of
`i - s.i` to
compare integers avoids overflow.

## Function Call Operator Overloading

The function call operator,
`()`, can be
overloaded by declaring a function named
`opCall`:

``` d_code
struct F
{
    int opCall();
    int opCall(int x, int y, int z);
}

void main()
{
    F f;
    int i;

    i = f();      // same as i = f.opCall();
    i = f(3,4,5); // same as i = f.opCall(3,4,5);
}
```

In this way a struct or class object can behave as if it were a
function.

``` d_code
struct Multiplier
{
    int factor;
    this(int num) { factor = num; }
    int opCall(int value) { return value * factor; }
}

void main()
{
    Multiplier m = Multiplier(10);  // invoke constructor
    assert(m.factor == 10);
    int result = m(5);              // invoke opCall
    assert(result == 50);
}
```

### Static opCall

`static opCall` also works as expected for a function call operator with
type names.

``` d_code
struct Double
{
    static int opCall(int x) { return x * 2; }
}

void main()
{
    int i = Double(2);
    assert(i == 4);
}
```

Note that merely declaring a
`static opCall` automatically disables [struct
literal](../spec/struct.html#StructLiteral) syntax.

Mixing struct constructors and
`static opCall` is not allowed.

``` d_code
struct S
{
    this(int i) {}
    static S opCall()  // disallowed due to constructor
    {
        return S.init;
    }
}
```

Note: `static opCall` can be used to simulate struct constructors with no
arguments, but this is not recommended practice. Instead, the preferred
solution is to use a factory function to create struct instances.

## Assignment Operator Overloading

The assignment operator
`=` can be
overloaded if the left hand side is an aggregate, and
`opAssign` is
a member function of that aggregate.

For struct types, operator overloading for the [identity
assignment](../spec/struct.html#assign-overload) is allowed, as well as
assignment from other types.

``` d_code
struct S
{
    // identity assignment, allowed.
    void opAssign(S rhs);

    // not identity assignment, also allowed.
    void opAssign(int);
}
S s;
s = S();      // Rewritten to s.opAssign(S());
s = 1;        // Rewritten to s.opAssign(1);
```

However for class types, assignment can only be overridden from a type
which does not convert to
`typeof(this)`.

**Rationale:** All class types have reference semantics, so identity
assignment rebinds the left-hand-side class reference to the one on the
right. If this was overridable then it would conflict conceptually with
a subclass implicitly converting to its base class.

``` d_code
class C
{
    // If X is the same type as C or a type which is
    // implicitly convertible to C, then opAssign would
    // accept identity assignment, which is disallowed.
    // C opAssign(...);
    // C opAssign(X);
    // C opAssign(X, ...);
    // C opAssign(X ...);
    // C opAssign(X, U = defaultValue, etc.);

    // not an identity assignment - allowed
    void opAssign(int);
}
C c = new C();
c = new C();  // Rebinding referencee
c = 1;        // Rewritten to c.opAssign(1);
```

### Index Assignment Operator Overloading

If the left hand side of an assignment is an index operation on a struct
or class instance, it can be overloaded by providing an
`opIndexAssign`
member function. Expressions of the form
`a[`*b*<sub>1</sub>,
*b*<sub>2</sub>, ...
*b*<sub>n</sub>`] = c` are rewritten as
`a.opIndexAssign(c,`
*b*<sub>1</sub>, *b*<sub>2</sub>, ...
*b*<sub>n</sub>`)`.

``` d_code
struct A
{
    int opIndexAssign(int value, size_t i1, size_t i2);
}

void test()
{
    A a;
    a[i,3] = 7;  // same as a.opIndexAssign(7,i,3);
}
```

### Slice Assignment Operator Overloading

If the left hand side of an assignment is a slice operation on a struct
or class instance, it can be overloaded by implementing an
`opIndexAssign`
member function that takes the return value of the
`opSlice`
function as parameter(s). Expressions of the form
`a[`*i*..*j*`] = c` are rewritten as
`a.opIndexAssign(c,`
`a.opSlice!0(`*i*,
*j*`))`, and
`a[] = c` as
`a.opIndexAssign(c)`.

See [Array Indexing and Slicing Operators Overloading](#array-ops) for
more details.

``` d_code
struct A
{
    int opIndexAssign(int v);  // overloads a[] = v
    int opIndexAssign(int v, size_t[2] slice);  // overloads a[i .. j] = v
    size_t[2] opSlice(size_t dim)(size_t i, size_t j);  // overloads i .. j
}

void test()
{
    A a;
    int v;

    a[] = v;  // same as a.opIndexAssign(v);
    a[3..4] = v;  // same as a.opIndexAssign(v, a.opSlice!0(3,4));
}
```

For backward compatibility, if rewriting
`a[`*i*..*j*`]`
as
`a.opIndexAssign(a.opSlice!0(`*i*,
*j*`))` fails
to compile, the legacy rewrite
`opSliceAssign(c,`
*i*, *j*`)` is
used instead.

## Op Assignment Operator Overloading

The following op assignment operators are overloadable:

|                                                                                                                             |                                                                |                                                                                                                                                                                           |                                                                                                                                                                                           |                                                                                                                                                                                                                                                         |                                                                 |                                                                                                                            |
|-----------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| `+=`                                                              | `-=` | `*=`                                                                                                                           | `/=`                                                                                                                            | `%``=`                                                                                                                              | `^^=` | `&``=` |
| `|``=` | `^=` | `<``<``=` | `>``>``=` | `>``>``>``=` | `~=`  |                                                                                                                            |

Overloadable Op Assignment Operators

The expression:

``` d_code
a op= b
```

is rewritten as:

``` d_code
a.opOpAssign!("op")(b)
```

Example:

``` d_code
struct S
{
    int i;
    void opOpAssign(string op: "+")(int rhs) { i += rhs; }
}

S s = {2};
s += 3;
assert(s.i == 5);
```

### Index Op Assignment Operator Overloading

If the left hand side of an *op*= is an index expression on a struct or
class instance and
`opIndexOpAssign`
is a member:

``` d_code
a[b1, b2, ... bn] op= c
```

it is rewritten as:

``` d_code
a.opIndexOpAssign!("op")(c, b1, b2, ... bn)
```

### Slice Op Assignment Operator Overloading

If the left hand side of an *op*= is a slice expression on a struct or
class instance and
`opIndexOpAssign`
is a member:

``` d_code
a[i..j] op= c
```

it is rewritten as:

``` d_code
a.opIndexOpAssign!("op")(c, a.opSlice(i, j))
```

and

``` d_code
a[] op= c
```

it is rewritten as:

``` d_code
a.opIndexOpAssign!("op")(c)
```

For backward compatibility, if the above rewrites fail and
`opSliceOpAssign`
is defined, then the rewrites
`a.opSliceOpAssign(c, i, j)` and
`a.opSliceOpAssign(c)`
are tried, respectively.

## Array Indexing and Slicing Operators Overloading

The array indexing and slicing operators are overloaded by implementing
the `opIndex`,
`opSlice`, and
`opDollar`
methods. These may be combined to implement multidimensional arrays.

### Index Operator Overloading

Expressions of the form
`arr[`*b*<sub>1</sub>,
*b*<sub>2</sub>, ...
*b*<sub>n</sub>`]`
are translated into
`arr.opIndex(`*b*<sub>1</sub>,
*b*<sub>2</sub>, ...
*b*<sub>n</sub>`)`.
For example:

``` d_code
struct A
{
    int opIndex(size_t i1, size_t i2, size_t i3);
}

void test()
{
    A a;
    int i;
    i = a[5,6,7];  // same as i = a.opIndex(5,6,7);
}
```

In this way a struct or class object can behave as if it were an array.

If an index expression can be rewritten using
`opIndexAssign`
or
`opIndexOpAssign`,
those are preferred over
`opIndex`.

### Slice Operator Overloading

Overloading the slicing operator means overloading expressions like
`a[]` or
`a[`*i*..*j*`]`,
where the expressions inside the square brackets contain slice
expressions of the form *i*..*j*.

To overload
`a[]`,
simply define
`opIndex` with
no parameters:

``` d_code
struct S
{
    int[] impl;
    int[] opIndex()
    {
        return impl[];
    }
}

void main()
{
    auto s = S([1,2,3]);
    int[] t = s[]; // calls s.opIndex()
    assert(t == [1,2,3]);
}
```

To overload array slicing of the form
`a[`*i*..*j*`]`,
two steps are needed. First, the expressions of the form *i*..*j* are
translated via
`opSlice!0`
into objects that encapsulate the endpoints *i* and *j*. Then these
objects are passed to
`opIndex` to
perform the actual slicing.

``` d_code
struct S
{
    int[] impl;

    int[] opSlice(size_t dim: 0)(size_t i, size_t j)
    {
        return impl[i..j];
    }
    int[] opIndex()(int[] slice) { return slice; }
}

void main()
{
    auto s = S([1, 2, 3]);
    int[] t = s[0..2]; // calls s.opIndex(s.opSlice!0(0, 2))
    assert(t == [1, 2]);
}
```

This design was chosen in order to support mixed indexing and slicing in
multidimensional arrays; for example, in translating expressions like
`arr[1, 2..3, 4]`. More precisely, an expression of the form
`arr[`*b*<sub>1</sub>,
*b*<sub>2</sub>, ...
*b*<sub>n</sub>`]`
is translated into
`arr.opIndex(`*c*<sub>1</sub>,
*c*<sub>2</sub>, ...
*c*<sub>n</sub>`)`.
Each argument *b*<sub>i</sub> can be either a single expression, in
which case it is passed directly as the corresponding argument
*c*<sub>i</sub> to
`opIndex`; or
it can be a slice expression of the form
*x*<sub>i</sub>`..`*y*<sub>i</sub>,
in which case the corresponding argument *c*<sub>i</sub> to
`opIndex` is
`arr.opSlice!i(`*x*<sub>i</sub>`,`*y*<sub>i</sub>`)`.
Namely:

| ***op***                                                                            | ***rewrite***                                                                                                                       |
|-------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------|
| `arr[1, 2, 3]`          | `arr.opIndex(1, 2, 3)`                                                    |
| `arr[1..2, 3..4, 5..6]` | `arr.opIndex(arr.opSlice!0(1,2), arr.opSlice!1(3,4), arr.opSlice!2(5,6))` |
| `arr[1, 2..3, 4]`       | `arr.opIndex(1, arr.opSlice!1(2,3), 4)`                                   |

Similar translations are done for assignment operators involving
slicing, for example:

| ***op***                                                                          | ***rewrite***                                                                                                  |
|-----------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|
| `arr[1, 2..3, 4] = c` | `arr.opIndexAssign(c, 1, arr.opSlice!1(2, 3), 4)`    |
| `arr[2, 3..4] += c`   | `arr.opIndexOpAssign!"+"(c, 2, arr.opSlice!1(2, 3))` |

The intention is that
`opSlice!i`
should return a user-defined object that represents an interval of
indices along the
`i`'th
dimension of the array. This object is then passed to
`opIndex` to
perform the actual slicing operation. If only one-dimensional slicing is
desired,
`opSlice` may
be declared without the compile-time parameter
`i`.

Note that in all cases,
`arr` is only
evaluated once. Thus, an expression like
`getArray()[1, 2..3, \$-1]=c` has the effect of:

``` d_code
auto __tmp = getArray();
__tmp.opIndexAssign(c, 1, __tmp.opSlice!1(2,3), __tmp.opDollar!2 - 1);
```

where the initial function call to
`getArray` is
only executed once.

**Note:** For backward compatibility,
`a[]` and
`a[`*i*..*j*`]`
can also be overloaded by implementing
`opSlice()`
with no arguments and
`opSlice(`*i*,
*j*`)` with
two arguments, respectively. This only applies for one-dimensional
slicing, and dates from when D did not have full support for
multidimensional arrays. This usage of
`opSlice` is
discouraged.

### Dollar Operator Overloading

Within the arguments to array index and slicing operators,
`\$` gets
translated to
`opDollar!i`,
where `i` is
the position of the expression
`\$` appears
in. For example:

| ***op***                                                                         | ***rewrite***                                                                                                      |
|----------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| `arr[\$-1, \$-2, 3]` | `arr.opIndex(arr.opDollar!0 - 1, arr.opDollar!1 - 2, 3)` |
| `arr[1, 2, 3..\$]`   | `arr.opIndex(1, 2, arr.opSlice!2(3, arr.opDollar!2))`    |

The intention is that
`opDollar!i`
should return the length of the array along its
`i`'th
dimension, or a user-defined object representing the end of the array
along that dimension, that is understood by
`opSlice` and
`opIndex`.

``` d_code
struct Rectangle
{
    int width, height;
    int[][] impl;

    this(int w, int h)
    {
        width = w;
        height = h;
        impl = new int[][](w, h);
    }
    int opIndex(size_t i1, size_t i2)
    {
        return impl[i1][i2];
    }
    int opDollar(size_t pos)()
    {
        static if (pos==0)
            return width;
        else
            return height;
    }
}

void main()
{
    auto r = Rectangle(10,20);
    int i = r[$-1, 0];    // same as: r.opIndex(r.opDollar!0, 0),
                          // which is r.opIndex(r.width-1, 0)
    int j = r[0, $-1];    // same as: r.opIndex(0, r.opDollar!1)
                          // which is r.opIndex(0, r.height-1)
}
```

As the above example shows, a different compile-time argument is passed
to `opDollar`
depending on which argument it appears in. A
`\$` appearing
in the first argument gets translated to
`opDollar!0`,
a `\$`
appearing in the second argument gets translated to
`opDollar!1`,
and so on. Thus, the appropriate value for
`\$` can be
returned to implement multidimensional arrays.

Note that
`opDollar!i`
is only evaluated once for each
`i` where
`\$` occurs in
the corresponding position in the indexing operation. Thus, an
expression like
`arr[\$-sqrt(\$), 0, \$-1]` has the effect of:

``` d_code
auto __tmp1 = arr.opDollar!0;
auto __tmp2 = arr.opDollar!2;
arr.opIndex(__tmp1 - sqrt(__tmp1), 0, __tmp2 - 1);
```

If `opIndex`
is declared with only one argument, the compile-time argument to
`opDollar` may
be omitted. In this case, it is illegal to use
`\$` inside an
array indexing expression with more than one argument.

### Complete Example

The code example below shows a simple implementation of a 2-dimensional
array with overloaded indexing and slicing operators. The explanations
of the various constructs employed are given in the sections following.

``` d_code
struct Array2D(E)
{
    E[] impl;
    int stride;
    int width, height;

    this(int width, int height, E[] initialData = [])
    {
        impl = initialData;
        this.stride = this.width = width;
        this.height = height;
        impl.length = width * height;
    }

    // Index a single element, e.g., arr[0, 1]
    ref E opIndex(int i, int j) { return impl[i + stride*j]; }

    // Array slicing, e.g., arr[1..2, 1..2], arr[2, 0..$], arr[0..$, 1].
    Array2D opIndex(int[2] r1, int[2] r2)
    {
        Array2D result;

        auto startOffset = r1[0] + r2[0]*stride;
        auto endOffset = r1[1] + (r2[1] - 1)*stride;
        result.impl = this.impl[startOffset .. endOffset];

        result.stride = this.stride;
        result.width = r1[1] - r1[0];
        result.height = r2[1] - r2[0];

        return result;
    }
    auto opIndex(int[2] r1, int j) { return opIndex(r1, [j, j+1]); }
    auto opIndex(int i, int[2] r2) { return opIndex([i, i+1], r2); }

    // Support for `x..y` notation in slicing operator for the given dimension.
    int[2] opSlice(size_t dim)(int start, int end)
        if (dim >= 0 && dim < 2)
    in { assert(start >= 0 && end <= this.opDollar!dim); }
    do
    {
        return [start, end];
    }

    // Support `$` in slicing notation, e.g., arr[1..$, 0..$-1].
    @property int opDollar(size_t dim : 0)() { return width; }
    @property int opDollar(size_t dim : 1)() { return height; }
}

void main()
{
    auto arr = Array2D!int(4, 3, [
        0, 1, 2,  3,
        4, 5, 6,  7,
        8, 9, 10, 11
    ]);

    // Basic indexing
    assert(arr[0, 0] == 0);
    assert(arr[1, 0] == 1);
    assert(arr[0, 1] == 4);

    // Use of opDollar
    assert(arr[$-1, 0] == 3);
    assert(arr[0, $-1] == 8);   // Note the value of $ differs by dimension
    assert(arr[$-1, $-1] == 11);

    // Slicing
    auto slice1 = arr[1..$, 0..$];
    assert(slice1[0, 0] == 1 && slice1[1, 0] == 2  && slice1[2, 0] == 3 &&
           slice1[0, 1] == 5 && slice1[1, 1] == 6  && slice1[2, 1] == 7 &&
           slice1[0, 2] == 9 && slice1[1, 2] == 10 && slice1[2, 2] == 11);

    auto slice2 = slice1[0..2, 1..$];
    assert(slice2[0, 0] == 5 && slice2[1, 0] == 6 &&
           slice2[0, 1] == 9 && slice2[1, 1] == 10);

    // Thin slices
    auto slice3 = arr[2, 0..$];
    assert(slice3[0, 0] == 2 &&
           slice3[0, 1] == 6 &&
           slice3[0, 2] == 10);

    auto slice4 = arr[0..3, 2];
    assert(slice4[0, 0] == 8 && slice4[1, 0] == 9 && slice4[2, 0] == 10);
}
```

## Forwarding

Member names not found in a class or struct can be forwarded to a
template function named
`opDispatch`
for resolution.

``` d_code
import std.stdio;

struct S
{
    void opDispatch(string s, T)(T i)
    {
        writefln("S.opDispatch('%s', %s)", s, i);
    }
}

class C
{
    void opDispatch(string s)(int i)
    {
        writefln("C.opDispatch('%s', %s)", s, i);
    }
}

struct D
{
    template opDispatch(string s)
    {
        enum int opDispatch = 8;
    }
}

void main()
{
    S s;
    s.opDispatch!("hello")(7);
    s.foo(7);

    auto c = new C();
    c.foo(8);

    D d;
    writefln("d.foo = %s", d.foo);
    assert(d.foo == 8);
}
```

## D1 style operator overloading

The [D1 operator overload
mechanisms](http://digitalmars.com/d/1.0/operatoroverloading.html) are
deprecated.
