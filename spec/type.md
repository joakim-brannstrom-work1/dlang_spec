# Types

D is statically typed. Every expression has a type. Types constrain the values an expression can hold, and determine the semantics of operations on those values.

Types are categorized as:
- **Basic Data Types**: Leaf types (integers, floats, characters, void).
- **Derived Data Types**: Build on leaf types (pointers, arrays, delegates, functions).
- **User-Defined Types**: Aggregates of basic and derived types (enums, structs, classes, interfaces).

## Basic Data Types

| Keyword | Default Initializer | Description |
|---------|---------------------|-------------|
| `void` | no default initializer | `void` has no value |
| `bool` | `false` | boolean value |
| `byte` | `0` | signed 8 bits |
| `ubyte` | `0u` | unsigned 8 bits |
| `short` | `0` | signed 16 bits |
| `ushort` | `0u` | unsigned 16 bits |
| `int` | `0` | signed 32 bits |
| `uint` | `0u` | unsigned 32 bits |
| `long` | `0L` | signed 64 bits |
| `ulong` | `0uL` | unsigned 64 bits |
| `float` | `float.nan` | 32 bit floating point |
| `double` | `double.nan` | 64 bit floating point |
| `real` | `real.nan` | largest floating point size available |
| `char` | `'\xFF'` | unsigned 8 bit (UTF-8 code unit) |
| `wchar` | `'\uFFFF'` | unsigned 16 bit (UTF-16 code unit) |
| `dchar` | `'\U0000FFFF'` | unsigned 32 bit (UTF-32 code unit) |

**Notes:**
- `real` has at least the range and precision of `double`. On x86 CPUs it is often 80-bit.
- `cent` and `ucent` (128-bit integers) are deprecated.
- Complex and imaginary types (`ifloat`, `cfloat`, etc.) are deprecated in favor of `std.complex.Complex`.

## Derived Data Types

Derived types include:
- **Pointers**: `T*`
- **Static Arrays**: `T[n]`
- **Dynamic Arrays**: `T[]`
- **Associative Arrays**: `T[K]`
- **Function Types**: `Type function(Parameters)`
- **Delegate Types**: `Type delegate(Parameters)`

```d
int* p;          // pointer
int[2] sa;       // static array
int[] da;        // dynamic array/slice
int[string] aa;  // associative array
void function() fp; // function pointer
```

### Pointers

A pointer to type `T` holds an address of an object of type `T`. Access the value with the `*` dereference operator. A pointer defaults to `null`.

```d
int* p;
assert(p == null);
p = new int(5);
assert(*p == 5);
(*p)++;
assert(*p == 6);
```

Dereferencing a `null` pointer typically aborts the program. Dereferencing an invalid (non-null but not pointing to valid `T`) pointer is undefined behavior.

Use the `&` (address of) operator to point to an existing object:
```d
int i = 2;
int* p = &i;
*p = 4;
assert(i == 4);
```

## User-Defined Types

- **Enums**: Defined with `enum`. Implicitly convert to their base type.
- **Structs and Unions**: Value types. Defined with `struct` or `union`.
- **Classes**: Reference types. Defined with `class`.
- **Interfaces**: Reference types. Defined with `interface`.

## Implicit Conversions

D allows automatic implicit conversions under specific rules:

- All types implicitly convert to `noreturn`.
- Static and dynamic arrays implicitly convert to `void` arrays.
- Function pointers and delegates convert to covariant types.
- Enums implicitly convert to their base type.

### Class Conversions

A derived class implicitly converts to its base class. The reverse requires an explicit cast.

```d
class Base {}
class Derived : Base {}
Base bd = new Derived();              // implicit conversion
Derived db = cast(Derived)new Base(); // explicit conversion
```

Dynamic arrays of derived classes implicitly convert to dynamic arrays of base classes if elements are both `const` or both `immutable`. Static arrays follow similar rules but also allow mutable-to-mutable conversions.

```d
const(Base)[] ca = (const(Derived)[]).init;
immutable(Base)[] ia = (immutable(Derived)[]).init;
Base[3] ma = (Derived[3]).init;
```

### Integer Promotions

Smaller integer types are promoted to `int` or `uint` before operations:

| From | To |
|------|----|
| `bool`, `byte`, `ubyte`, `short`, `ushort`, `char`, `wchar` | `int` |
| `dchar` | `uint` |

Enums with these base types follow the same promotion rules.

```d
byte a;
auto b = a + a;
static assert(is(typeof(b) == int));
```

**Rationale:** 32-bit operations are often faster, and promotion helps avoid accidental overflow.

### Usual Arithmetic Conversions

Binary operators convert operands to a common type using these rules (in order):
1. If either is `real`, convert the other to `real`.
2. Else if either is `double`, convert to `double`.
3. Else if either is `float`, convert to `float`.
4. Else apply integer promotions, then:
   - If both are same type, no conversion.
   - If both signed or both unsigned, smaller converts to larger.
   - If signed is larger than unsigned, unsigned converts to signed.
   - Otherwise, signed converts to unsigned.

```d
int i; uint u;
static assert(is(typeof(i + u) == uint));
static assert(is(typeof(long() - u) == long));

float f; double d;
static assert(is(typeof(f * d) == double));
```

### Enum Conversions

If operands involve enums after usual arithmetic conversions:
1. Same enum type: result is that enum type.
2. One enum and its base type: result is base type.
3. Different enums: result is the closest common base type.

```d
enum E { a, b }
enum F { x, y }

E e = E.a;
e = e | E.c; // OK, result is E
// e = e + 4; // Error, result is int, cannot assign to E
int i = e + 4; // OK
e += 4; // OK, compound assignment implicitly casts
```

### Integer to Integer Conversions

An integer `I` implicitly converts to `J` if `J.sizeof >= I.sizeof`. Narrowing conversions require explicit casts.

```d
void f(byte b, ubyte ub, short s)
{
    b = ub; // OK
    s = b;  // OK (widening)
    b = s;  // Error (narrowing)
}
```

### Integer to Floating Point

Integral types implicitly convert to floating point types. Floating point cannot implicitly convert to integral types.

```d
void f(int i, float f)
{
    f = i; // OK
    i = f; // Error
}
```

### Narrowing Conversions via Range Analysis

D allows certain integer expressions to implicitly convert to a narrower type if compile-time range analysis proves the result fits.

```d
void fun(char c, int i, ubyte b)
{
    short s = c + 100; // OK, range fits in short
    ubyte j = i & 0x3F; // OK, result 0..63 fits in ubyte
    // ubyte k = i & 0x14A; // Error, 0x14A > ubyte.max
}
```

Mutable variables do not retain tracked ranges after assignment; use `const` to preserve known ranges.

## bool Type

`bool` is a byte-sized type holding `true` or `false`. Valid operators: `&`, `|`, `^`, `&=`, `|=`, `^=`, `!`, `&&`, `||`, `?:`.

- `bool` implicitly converts to integral types (`false` -> 0, `true` -> 1).
- Literals `0` and `1` implicitly convert to `false` and `true`.
- Casting to `bool` tests `!= 0` for arithmetic types, `!= null` for pointers/references.

```d
byte i = 2;
bool b = cast(bool) i; // OK, tests i != 0
assert(b);
```

**Undefined Behavior:** Interpreting a byte value other than 0 or 1 as `bool` (e.g., via overlapping unions or unsafe casts).

## Function Types

A function type has the form `Type function(Parameters)`. Function types cannot be instantiated directly. Instead, use function pointers or delegates:

```bnf
Type function Parameters FunctionAttributesopt
Type delegate Parameters MemberFunctionAttributesopt
```

Function types are primarily used for type tests, aliases, or as target types for pointers/delegates.
