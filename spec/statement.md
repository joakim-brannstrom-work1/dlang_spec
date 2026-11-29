# Statements

The order of execution within a function is controlled by *Statement*s. A function's body consists of a sequence of zero or more *Statement*s. Execution occurs in lexical order, though certain statements may have deferred effects. A *Statement* has no value; it is executed for its effects.

```bnf
Statement:
    EmptyStatement
    NonEmptyStatement
    ScopeBlockStatement

EmptyStatement:
    ;

NoScopeNonEmptyStatement:
    NonEmptyStatement
    BlockStatement

NoScopeStatement:
    EmptyStatement
    NonEmptyStatement
    BlockStatement

NonEmptyOrScopeBlockStatement:
    NonEmptyStatement
    ScopeBlockStatement

NonEmptyStatement:
    NonEmptyStatementNoCaseNoDefault
    CaseStatement
    CaseRangeStatement
    DefaultStatement

NonEmptyStatementNoCaseNoDefault:
    LabeledStatement
    ExpressionStatement
    DeclarationStatement
    IfStatement
    WhileStatement
    DoStatement
    ForStatement
    ForeachStatement
    SwitchStatement
    FinalSwitchStatement
    ContinueStatement
    BreakStatement
    ReturnStatement
    GotoStatement
    WithStatement
    SynchronizedStatement
    TryStatement
    ScopeGuardStatement
    AsmStatement
    MixinStatement
    ForeachRangeStatement
    PragmaStatement
    ConditionalStatement
    StaticForeachStatement
    ImportDeclaration
```

Any ambiguities in the grammar between *Statement*s and *Declaration*s are resolved by the declarations taking precedence. Wrapping such a statement in parentheses will disambiguate it in favor of being a *Statement*.

```bnf
ScopeStatement:
    NonEmptyStatement
    BlockStatement
```

A new scope for local symbols is introduced for the *NonEmptyStatement* or *BlockStatement*.

Even though a new scope is introduced, local symbol declarations cannot shadow (hide) other local symbol declarations in the same function.

```d
void func1(int x)
{
    int x;    // illegal, x shadows parameter x

    int y;

    { int y; } // illegal, y shadows enclosing scope's y

    void delegate() dg;
    dg = { int y; }; // ok, this y is not in the same function

    struct S
    {
        int y;    // ok, this y is a member, not a local
    }

    { int z; }
    { int z; }  // ok, this z is not shadowing the other z

    { int t; }
    { t++;   }  // illegal, t is undefined
}
```

**Best Practices:** Local declarations within a function should all have unique names, even if they are in non-overlapping scopes.

## Scope Block Statement

```bnf
ScopeBlockStatement:
    BlockStatement
```

A scope block statement introduces a new scope for the *BlockStatement*.

## Labeled Statement

Statements can be labeled. A label is an identifier that precedes a statement.

```bnf
LabeledStatement:
    Identifier :
    Identifier : Statement
```

Any statement can be labeled, including empty statements, and so can serve as the target of a `goto` statement. Labeled statements can also serve as the target of a `break` or `continue` statement.

A label can appear without a following statement at the end of a block.

Labels are in a name space independent of declarations, variables, types, etc. Even so, labels cannot have the same name as local declarations. The label name space is the body of the function they appear in. Label name spaces do not nest, i.e. a label inside a block statement is accessible from outside that block.

Labels in one function cannot be referenced from another function.

## Block Statement

```bnf
BlockStatement:
    { }
    { StatementList }

StatementList:
    Statement
    Statement StatementList
```

A block statement is a sequence of statements enclosed by `{ }`. The statements are executed in lexical order, until the end of the block is reached or a statement transfers control elsewhere.

## Expression Statement

```bnf
ExpressionStatement:
    Expression ;
```

The expression is evaluated.

Expressions that have no effect, like `(x + x)`, are illegal as expression statements unless they are cast to `void`.

```d
int x;
x++;               // ok
x;                 // illegal
1+1;               // illegal
cast(void)(x + x); // ok
```

## Declaration Statement

Declaration statements define variables, and declare types, templates, functions, imports, conditionals, static foreaches, and static asserts.

```bnf
DeclarationStatement:
    StorageClassesopt Declaration
```

Some declaration statements:

```d
int a;        // declare a as type int and initialize it to 0
struct S { }  // declare struct s
alias myint = int;
```

## If Statement

If statements provide simple conditional execution of statements.

```bnf
IfStatement:
    if ( IfCondition ) ThenStatement
    if ( IfCondition ) ThenStatement else ElseStatement

IfCondition:
    Expression
    IfConditionStorageClasses Identifier = Expression
    IfConditionStorageClassesopt BasicType Declarator = Expression

IfConditionStorageClasses:
    IfConditionStorageClass
    IfConditionStorageClass IfConditionStorageClasses

IfConditionStorageClass:
    scope
    auto
    ref
    TypeCtor

ThenStatement:
    ScopeStatement

ElseStatement:
    ScopeStatement
```

If there is a declared *Identifier* variable, it is evaluated. Otherwise, *Expression* is evaluated. The result is converted to a boolean.

If the boolean is `true`, the *ThenStatement* is transferred to, otherwise the *ElseStatement* is transferred to.

The *ElseStatement* is associated with the innermost `if` statement which does not already have an associated *ElseStatement*.

### Boolean Conditions

The following type instances are supported in a condition:

- Fundamental types are `true` when non-zero
- Pointers are `true` when non-null
- Reference types are `true` when non-null
- A user-defined type with a valid `opCast!bool()` method will be called for the result. Otherwise, any `alias this` member declaration will be used if its target type itself matches one of these rules.
- An enum type is `true` if its base type matches one of these rules.

If none of these are valid, it is an error to use the value in a condition.

**Note:** A dynamic array `a` can be used in a condition, which is `true` when `a !is []`. However, using an array as a boolean condition should be avoided as it can be bug-prone. This may be disallowed in a future edition.

### Condition Variables

When an *Identifier* form of *IfCondition* is used, a variable is declared with that name and initialized to the value of the *Expression*.

- If both `auto` and `ref` are present among *IfConditionStorageClasses*, the variable is a reference if and only if the *Expression* is an lvalue.
- If `ref` is present without `auto`, the variable is a reference and *Expression* must be an lvalue.
- If `auto` is present without `ref`, the type of the variable is the same as *Expression*.

The scope of the variable is the *ThenStatement* only.

```d
import std.regex;

if (auto m = matchFirst("abcdef", "b(c)d"))
{
    writefln("[%s]", m.pre);    // prints [a]
    writefln("[%s]", m.post);   // prints [ef]
    writefln("[%s]", m[0]);     // prints [bcd]
    writefln("[%s]", m[1]);     // prints [c]
}
else
{
    writeln("no match");
    //writeln(m.post); // Error: undefined identifier 'm'
}
//writeln(m.pre);      // Error: undefined identifier 'm'
```

## While Statement

```bnf
WhileStatement:
    while ( IfCondition ) ScopeStatement
```

A *While Statement* implements a simple loop.

If the *IfCondition* is an *Expression*, it is evaluated and must have a type that can be converted to a boolean. If it's `true` the *ScopeStatement* is executed. After the *ScopeStatement* is executed, the *Expression* is evaluated again, and if `true` the *ScopeStatement* is executed again. This continues until the *Expression* evaluates to `false`.

```d
int i = 0;
while (i < 10)
{
    foo(i);
    ++i;
}
```

If the *IfCondition* declares a variable, it is initialized and evaluated on every loop iteration.

A *BreakStatement* will exit the loop.

A *ContinueStatement* will transfer directly to evaluating *IfCondition* again.

## Do Statement

```bnf
DoStatement:
    do ScopeStatement  while ( Expression ) ;
```

Do while statements implement simple loops.

*ScopeStatement* is executed. Then *Expression* is evaluated and must have a type that can be converted to a boolean. If it's `true` the loop is iterated again. This continues until the *Expression* evaluates to `false`.

```d
int i = 0;
do
{
    foo(i);
} while (++i < 10);
```

A *BreakStatement* will exit the loop. A *ContinueStatement* will transfer directly to evaluating *Expression* again.

## For Statement

For statements implement loops with initialization, test, and increment clauses.

```bnf
ForStatement:
    for ( Initialize Testopt ; Incrementopt ) ScopeStatement

Initialize:
    ;
    NoScopeNonEmptyStatement

Test:
    Expression

Increment:
    Expression
```

*Initialize* is executed. *Test* is evaluated and must have a type that can be converted to a boolean. If *Test* is `true` the *ScopeStatement* is executed. After execution, *Increment* is executed. Then *Test* is evaluated again, and if `true` the *ScopeStatement* is executed again. This continues until the *Test* evaluates to `false`.

A *BreakStatement* will exit the loop. A *ContinueStatement* will transfer directly to the *Increment*.

A *ForStatement* creates a new scope. If *Initialize* declares a variable, that variable's scope extends through *ScopeStatement*. For example:

```d
for (int i = 0; i < 10; i++)
    foo(i);
```

is equivalent to:

```d
{
    int i;
    for (i = 0; i < 10; i++)
        foo(i);
}
```

*ScopeStatement* cannot be an empty statement:

```d
for (int i = 0; i < 10; i++)
    ;       // illegal
```

Use instead:

```d
for (int i = 0; i < 10; i++)
{
}
```

*Initialize* may be just `;`. *Test* may be omitted, and if so, it is treated as if it evaluated to `true`.

**Best Practices:** Consider replacing *ForStatements* with `Foreach` Statements or `Foreach Range` Statements. Foreach loops are easier to understand, less prone to error, and easier to refactor.

## Foreach Statement

A `foreach` statement iterates a series of values.

```bnf
AggregateForeach:
    Foreach ( ForeachTypeList ; ForeachAggregate )

ForeachStatement:
    AggregateForeach NoScopeNonEmptyStatement

Foreach:
    foreach
    foreach_reverse

ForeachTypeList:
    ForeachType
    ForeachType , ForeachTypeList

ForeachType:
    ForeachTypeAttributesopt BasicType Declarator
    ForeachTypeAttributesopt Identifier
    ForeachTypeAttributesopt alias Identifier

ForeachTypeAttributes:
    ForeachTypeAttribute
    ForeachTypeAttribute ForeachTypeAttributes

ForeachTypeAttribute:
    enum
    ref
    scope
    TypeCtor

ForeachAggregate:
    Expression
```

*ForeachAggregate* is evaluated. It must evaluate to an expression which is a static array, dynamic array, associative array, struct, class, delegate, or sequence. The *NoScopeNonEmptyStatement* is executed, once for each element of the aggregate.

The number of variables declared in *ForeachTypeList* depends on the kind of aggregate. The declared variables are set at the start of each iteration.

- By default a single declared variable is a copy of the current element.
- If the *ForeachTypeAttribute* is `ref`, that variable will be a reference to the current element of the aggregate.
- If the *ForeachTypeAttribute* is `scope`, the variable will have `scope` semantics.

If not specified, the type of a *ForeachType* variable can be inferred from the type of the *ForeachAggregate*. Note that `auto` is not a valid *ForeachTypeAttribute*. The two `foreach` statements below are equivalent:

```d
int[] arr = [1, 2, 3];

foreach (int n; arr)
    writeln(n);

foreach (n; arr) // ok, n is an int
    writeln(n);
```

The aggregate must be loop invariant, meaning that elements cannot be added or removed from it in the *NoScopeNonEmptyStatement*.

A *BreakStatement* in the body of the foreach will exit the loop. A *ContinueStatement* will immediately start the next iteration.

### Foreach over Arrays

If the aggregate is a static or dynamic array, there can be one or two variables declared. If one, then the variable is said to be the *value*, which is set successively to each element of the array. The type of the variable, if specified, must be compatible with the array element type.

The *value* variable can modify array elements when declared with `ref`.

If there are two variables declared, the first is said to be the *index* and the second is said to be the *value* as above. *index* cannot be declared with `ref`. It is set to the index of the array element on each iteration. The index type can be inferred:

```d
char[] a = ['h', 'i'];

foreach (i, char c; a)
{
    writefln("a[%d] = '%c'", i, c);
}
```

For a dynamic array, the *index* type must be compatible with `size_t`, unless the array length is statically known to fit in a smaller integer type. Static arrays may use any integral type that spans the length of the array.

For `foreach`, the elements for the array are iterated over starting at index 0 and continuing to the last element of the array. For `foreach_reverse`, the array elements are visited in the reverse order.

### Foreach over Character Arrays

If the aggregate expression is a static or dynamic array of `char`s, `wchar`s, or `dchar`s, then the type of the *value* variable can be any of `char`, `wchar`, or `dchar`. In this manner any UTF array can be decoded into any UTF type:

```d
char[] a = "\xE2\x89\xA0".dup;  // \u2260 encoded as 3 UTF-8 bytes

foreach (dchar c; a)
{
    writefln("a[] = %x", c); // prints 'a[] = 2260'
}

dchar[] b = "\u2260"d.dup;

foreach (char c; b)
{
    writef("%x, ", c);  // prints 'e2, 89, a0, '
}
```

Aggregates can be string literals, which can be accessed as `char`, `wchar`, or `dchar` arrays:

```d
foreach (char c; "ab")
{
    writefln("'%s'", c);
}
foreach (wchar w; "xy")
{
    writefln("'%s'", w);
}
```

which would print:

```
'a'
'b'
'x'
'y'
```

### Foreach over Associative Arrays

If the aggregate expression is an associative array, there can be one or two variables declared. If one, then the variable is said to be the *value* set to the elements of the array, one by one. If the type of the variable is provided, it must implicitly convert from the array element type.

```d
// value type is int
int[string] userAges = ["john":30, "sue":32];

foreach (ref age; userAges)
{
    age++;
}
assert(userAges == ["john":31, "sue":33]);
```

If there are two variables declared, the first is said to be the *index* and the second is said to be the *value*. The *index* must be compatible with the indexing type of the associative array. It cannot be `ref`, and it is set to be the index of the array element.

```d
// index type is string, value type is double
double[string] aa = ["pi":3.14, "e":2.72];

foreach (string s, double d; aa)
{
    writefln("aa['%s'] = %g", s, d);
}
```

The order in which the elements of the array are iterated over is unspecified for `foreach`. This is why `foreach_reverse` for associative arrays is illegal.

### Foreach over Structs and Classes with opApply

If the aggregate expression is a struct or class object, the `foreach` is defined by the special `opApply` member function, and the `foreach_reverse` behavior is defined by the special `opApplyReverse` member function. These functions must each have the signature below:

```bnf
OpApplyDeclaration:
    int opApply ( scope int delegate ( OpApplyParameters ) dg ) ;

OpApplyParameters:
    OpApplyParameter
    OpApplyParameter, OpApplyParameters

OpApplyParameter:
    ForeachTypeAttributesopt BasicType Declarator
```

where each *OpApplyParameter* of `dg` must match a *ForeachType* in a *ForeachStatement*, otherwise the *ForeachStatement* will cause an error.

Any *ForeachTypeAttribute* cannot be `enum`.

There can be multiple `opApply` and `opApplyReverse` functions - one is selected by matching each parameter of `dg` to each *ForeachType* declared in the *ForeachStatement*.

The body of the apply function iterates over the elements it aggregates, passing each one in successive calls to the `dg` delegate. The delegate return value determines whether to interrupt iteration:

- If the result is nonzero, apply must cease iterating and return that value.
- If the result is 0, then iteration should continue. If there are no more elements to iterate, apply must return 0.

The result of calling the delegate will be nonzero if the *ForeachStatement* body executes a matching *BreakStatement*, *ReturnStatement*, or *GotoStatement* whose matching label is outside the *ForeachStatement*.

For example, consider a class that is a container for two elements:

```d
class Foo
{
    uint[] array;

    int opApply(scope int delegate(ref uint) dg)
    {
        foreach (e; array)
        {
            int result = dg(e);
            if (result)
                return result;
        }
        return 0;
    }
}

void main()
{
    import std.stdio;

    Foo a = new Foo();
    a.array = [73, 82, 2, 9];

    foreach (uint u; a)
    {
        if (u < 5)
            break;

        writeln(u);
    }
}
```

This would print:

```
73
82
```

**Important:** If `opApply` catches any exceptions, ensure that those exceptions did not originate from the delegate passed to `opApply`. The user would expect exceptions thrown from a `foreach` body to both terminate the loop, and propagate outside the `foreach` body.

#### Template opApply

`opApply` can also be a templated function, which will infer the types of parameters based on the *ForeachStatement*. For example:

```d
struct S
{
    import std.traits : ParameterTypeTuple;  // introspection template
    import std.stdio;

    int opApply(Dg)(scope Dg dg)
    if (ParameterTypeTuple!Dg.length == 2) // foreach with 2 parameters
    {
        writeln(2);
        return 0;
    }

    int opApply(Dg)(scope Dg dg)
    if (ParameterTypeTuple!Dg.length == 3) // foreach with 3 parameters
    {
        writeln(3);
        return 0;
    }
}

void main()
{
    foreach (int a, int b; S()) { }  // calls first opApply function
    foreach (int a, int b, float c; S()) { }  // calls second opApply function
}
```

### Foreach over Ranges

If the aggregate expression is a struct or class object, but the `opApply` for `foreach`, or `opApplyReverse` for `foreach_reverse` do not exist, then iteration can be done with range primitives. For `foreach`, this means the following properties and methods must be defined:

| Property | Purpose |
|----------|---------|
| `.empty` | returns true if no more elements |
| `.front` | return the leftmost element of the range |

| Method | Purpose |
|--------|---------|
| `.popFront()` | move the left edge of the range right by one |

Meaning:

```d
foreach (e; range) { ... }
```

translates to:

```d
for (auto __r = range; !__r.empty; __r.popFront())
{
    auto e = __r.front;
    ...
}
```

Similarly, for `foreach_reverse`, the following properties and methods must be defined:

| Property | Purpose |
|----------|---------|
| `.empty` | returns true if no more elements |
| `.back` | return the rightmost element of the range |

| Method | Purpose |
|--------|---------|
| `.popBack()` | move the right edge of the range left by one |

Meaning:

```d
foreach_reverse (e; range) { ... }
```

translates to:

```d
for (auto __r = range; !__r.empty; __r.popBack())
{
    auto e = __r.back;
    ...
}
```

Example with a linked list:

```d
struct Node
{
    int i;
    Node* next;
}

// range
struct List
{
    Node* node;

    bool empty() { return node == null; }

    ref int front() { return node.i; }

    void popFront() { node = node.next; }
}

void main()
{
    import std.stdio;
    auto l = new Node(1, new Node(2, null));
    auto r = List(l);

    foreach (e; r)
    {
        writeln(e);
    }
}
```

### Tuple Destructuring

Multiple loop variables are allowed if the `front` property returns a type that expands to a value sequence whose length matches the number of variables. Each variable is assigned to the corresponding value in the sequence. If there is only one variable, it will be a value sequence.

```d
import std.stdio;

// simple version of std.typecons.Tuple
struct Tuple(Types...) // takes a TypeSeq
{
    Types items; // ValueSeq
    alias items this; // decay to a value sequence
}

string s = "hello";

struct TupleRange
{
    size_t i;
    auto front() => Tuple!(size_t, char)(i, s[i]);
    bool empty() => i >= s.length;
    void popFront() { i++; }
}

void main()
{
    // Tuple destructuring
    foreach (i, c; TupleRange())
    {
        writeln(i, ": ", c);
    }
    writeln();
    // Tuple variable
    foreach (tup; TupleRange())
    {
        writefln("(%s, %s)", tup[0], tup[1]);
    }
}
```

See also: `std.typecons.Tuple`.

### Foreach over Delegates

If *ForeachAggregate* is a delegate, the type signature and behavior of the delegate is the same as for `opApply`. This enables many different named looping strategies to coexist in the same class or struct.

The delegate can generate the elements on the fly:

```d
// Custom loop implementation, that iterates over powers of 2 with
// alternating sign. The foreach loop body is passed in dg.
int myLoop(scope int delegate(int) dg)
{
    for (int z = 1; z < 128; z *= -2)
    {
        auto ret = dg(z);

        // If the loop body contains a break, ret will be non-zero.
        if (ret != 0)
            return ret;
    }
    return 0;
}

// Append each value in the iteration to an array
int[] result;
foreach (x; &myLoop)
{
    result ~= x;
}
assert(result == [1, -2, 4, -8, 16, -32, 64, -128]);
```

`foreach_reverse` with a delegate is an error.

### Foreach over Sequences

If the aggregate expression is a sequence, the loop body is statically expanded once for each element. This is the same as `Static Foreach` on a sequence.

There can be one or two iteration symbols declared. If one, then the symbol is an *element alias* of each element in the sequence in turn.

- If the sequence is a *TypeSeq*, the element alias is set to each type in turn.
- If the sequence is a *ValueSeq*, the element alias is set to each value in turn. If the type of the element alias is given, it must be compatible with the type of every sequence element. If no type is given, the type of the element alias will match the type of each sequence element, which may change between elements.

If there are two symbols declared, the first is the *index variable* and the second is the *element alias*. The index must be of `int`, `uint`, `long` or `ulong` type, it cannot be `ref`, and it is set to the index of each sequence element.

Example:

```d
import std.meta : AliasSeq;

void main()
{
    alias Seq = AliasSeq!(int, "literal", main);

    foreach (int i, sym; Seq)
    {
        pragma(msg, i, ": ", sym.stringof);
    }
}
```

Output:

```
0: int
1: "literal"
2: main()
```

Example:

```d
void fun()
{
    import std.meta : AliasSeq;

    alias values = AliasSeq!(7.4, "hi", [2,5]);

    foreach (sym; values)
    {
        pragma(msg, sym, " has type ", typeof(sym));
    }
}
```

Output:

```
7.4 has type double
hi has type string
[2, 5] has type int[]
```

### Foreach with ref

`ref` can be used to modify the elements of the *ForeachAggregate*. This works for containers that expose lvalue elements, and lvalue sequences.

```d
uint[2] a = [7, 8];

foreach (ref u; a)
{
    u++;
}
foreach (u; a)
{
    writeln(u);
}
```
