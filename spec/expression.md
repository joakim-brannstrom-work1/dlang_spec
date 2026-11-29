# Expressions

An expression is a sequence of operators and operands that specifies an evaluation, producing a value with a resulting type.

## Lvalues and Rvalues

**Lvalues** are expressions that refer to memory locations and can appear on the left side of assignments:
- Variables, function names, and `ref` function return values
- Member access via `.` when the member is a variable/field
- Results of: `+` (unary), `*`, `++`/`--` (prefix), `[]` indexing, assignment operators
- Conditional expressions when both branches are lvalues of the same type
- `cast` expressions applied to lvalues (for pointer conversions)

**Rvalues** are everything else: literals, enum values, and non-lvalue expressions.

The address-of operator `&` can only be applied to lvalues.

## Order of Evaluation

- **Binary expressions** (except assignment, `||`, `&&`): left-to-right
- **`||` and `&&`**: short-circuit evaluation (left first, right only if needed)
- **Conditional `? :`**: condition first, then the selected branch
- **Function calls**: arguments evaluated left-to-right for `extern(D)` linkage
- **Prefix `++`/`--`**: equivalent to `expr += 1` / `expr -= 1`
- **Postfix `++`/`--`**: returns old value, then increments/decrements

## Expression Categories

### Comma Expression

```d
x = 1, y = 1;  // evaluates both, result cannot be used
```

In D, the result of a comma expression cannot be used (unlike C). Only valid for side effects.

### Assignment Expressions

```d
=  +=  -=  *=  /=  %=
&=  |=  ^=  ~=  <<=  >>=  >>>=
```

- `a op= b` is equivalent to `a = cast(typeof(a))(a op b)` for built-in types
- Left operand must be an lvalue
- For structs with `opAssign`, calls the overloaded operator
- Result is an lvalue

### Conditional Expression

```d
result = condition ? expr1 : expr2;
```

Evaluates `condition` first, then either `expr1` (if true) or `expr2` (if false).

### Logical Operators

- `||` (logical OR): short-circuit, returns `bool`
- `&&` (logical AND): short-circuit, returns `bool`

### Bitwise Operators

- `|` (bitwise OR)
- `^` (bitwise XOR)
- `&` (bitwise AND)

### Comparison Operators

- `==` (equality), `!=` (inequality)
- `<`, `>`, `<=`, `>=` (relational)
- `in` (associative array lookup)

### Identity Expressions

- `is` (identity comparison, same as `==` for reference types)
- `!is` (negated identity)

For class/struct references, `is` checks if both refer to the same object.

### Shift Operators

- `<<` (left shift)
- `>>` (arithmetic right shift)
- `>>>` (logical right shift)

### Arithmetic Operators

- `+`, `-` (addition, subtraction)
- `*`, `/`, `%` (multiplication, division, modulo)
- Unary `+`, `-`, `~` (bitwise NOT)

### Pointer Operators

- `*` (dereference)
- `&` (address-of, lvalues only)
- Pointer arithmetic: `+`, `-`, `+=`, `-=`

### Indexing and Slicing

```d
arr[index]      // indexing (lvalue if arr is lvalue)
arr[low .. high]  // slicing (returns dynamic array)
```

### Member Access

```d
obj.field       // member access
obj.method()    // method call
Type.staticMember  // static member access
```

### Function Calls

Arguments evaluated left-to-right for `extern(D)` linkage.

### New Expression

```d
auto obj = new MyClass(args);  // heap allocation
auto arr = new int[10];        // dynamic array
```

### Cast Expressions

```d
cast(T) expr    // cast to type T
cast(int) ptr   // cast pointer
cast(const) x   // add const qualifier
```

Cast types:
- Integral conversions
- Floating-point conversions
- Pointer-to-pointer
- Class reference conversions (up/down casts)
- Interface casts
- Qualifier casts (`const`, `immutable`, `shared`)

### Delete Expression

```d
delete ptr;     // frees memory
delete arr;     // frees array
```

### Type Id Expression

```d
typeof(expr)    // type of expression
```

### String Literals

```d
"hello"              // string literal (immutable)
q{quoted}            // quoted string
`backtick`           // backtick string
r"raw string"        // raw string (no escapes)
x"hex string"        // hex string
a"ascii string"      // ASCII string
w"wchar string"      // wchar string
d"dchar string"      // dchar string
```

### Array Operations

```d
arr ~ elem       // append element
arr1 ~ arr2      // concatenate arrays
arr.length       // array length
arr.ptr          // pointer to elements
```

### Ternary Operator

```d
condition ? expr1 : expr2
```

### Is Expression

```d
is(T)                    // is T a valid type?
is(T == U)               // are T and U the same type?
is(T : U)                // can T implicitly convert to U?
is(T identifier)         // alias if T is valid
is(T identifier : U)     // alias with conversion check
```

### Traits Expressions

```d
__traits(allMembers, T)     // all members of T
__traits(getMember, T, "m") // get member by name
__traits(isAbstract, T)     // is T abstract?
__traits(compiles, expr)    // does expr compile?
```

### Assert Expression

```d
assert(condition);
assert(condition, message);
```

### Throw Expression

```d
throw new Exception("error");
```

### Assembly Expressions

```d
asm { ... }
```

### Mixin Expressions

```d
mixin("code");           // string mixin
mixin(template);         // template mixin
```

## Temporary Values

Temporaries (unnamed rvalues) have lifetimes managed automatically:
- Lifetime begins at evaluation point
- Destroyed at end of full expression in reverse order of creation
- Short-circuit expressions create separate temporary scopes

## Key Properties

| Expression | Result |
|------------|--------|
| `expr++` | Old value (rvalue) |
| `++expr` | New value (lvalue) |
| `expr--` | Old value (rvalue) |
| `--expr` | New value (lvalue) |
| `a = b` | Lvalue of `a` |
| `a ? b : c` | Lvalue if both `b` and `c` are lvalues of same type |

## Best Practices

1. Avoid relying on order of evaluation for function arguments with side effects
2. Prefer `is` over `==` for reference identity checks
3. Use `final switch` for exhaustive enum handling
4. Prefer `@safe` code which restricts certain cast operations
