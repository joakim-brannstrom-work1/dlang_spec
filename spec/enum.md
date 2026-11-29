# Enums

Enum declarations define a group of constants.

## Named Enums

Named enums create a distinct type with grouped constants:

```d
enum X { A, B, C }  // A=0, B=1, C=2
```

This defines type `X` with values `X.A`, `X.B`, `X.C`.

### Base Type

The underlying type can be explicit or inferred:

```d
enum Color { red, green, blue }        // base type: int (default)
enum Status : byte { ok = 0, error = 1 }  // explicit base type
```

If not specified, the base type is inferred from the first member's initializer, or defaults to `int`.

### Enum Variables

Variables of named enum type default to the first member:

```d
enum X { A = 3, B, C }

X x;
assert(x == X.A);  // x defaults to first member
```

### Type Safety

Named enums are type-safe:

```d
enum Foo { E }

Foo f;
int i;
i = f;           // OK: enum to base type
f = i;           // error: base type to enum
f = cast(Foo)i;  // OK: explicit cast
f = 0;           // error: no implicit int to enum
f = Foo.E;       // OK
```

### Enum Values

Members without explicit values are auto-incremented:

```d
enum E : char
{
    a,           // 0
    b = char.max,
    // c         // error: overflow
}
```

Rules:
- First member without initializer: 0
- Subsequent members without initializer: previous + 1
- Error if previous member is `EnumBaseType.max` (overflow)
- Error if `previous + 1 == previous` (floating point)

All members are in scope for initializers:

```d
enum C
{
    A = 4,
    B = A + 1,  // 5
    C = 3,
    D           // 4
}
```

### Opaque Enums

Empty enum body creates an opaque type:

```d
enum X;  // opaque enum
// X.init  // error: no default initializer
```

### Enum Properties

Named enums have compile-time properties:

| Property | Description |
|----------|-------------|
| `.init` | First enum member value |
| `.min` | Smallest enum member value |
| `.max` | Largest enum member value |
| `.sizeof` | Size of storage |

```d
enum Size { small = 1, medium = 5, large = 10 }
static assert(Size.init == Size.small);
static assert(Size.min == Size.small);
static assert(Size.max == Size.large);
```

## Anonymous Enums

Anonymous enums declare constants without creating a new type:

```d
enum { A = 3, B, C }  // A, B, C are plain integers in current scope
```

With explicit type:

```d
enum : byte { A = 1, B = 2 }  // values are byte type
```

Anonymous enum members can have explicit types:

```d
enum { int A = 5, long B = 10 }
```

## Enum Members in Classes/Structs

Enums can be nested in aggregates:

```d
class Foo
{
    enum Status { active, inactive }
    
    Status getStatus() { return Status.active; }
}
```

## Final Switch

Use `final switch` for exhaustive enum handling:

```d
enum Color { red, green, blue }

string colorName(Color c)
{
    final switch (c)
    {
        case Color.red: return "red";
        case Color.green: return "green";
        case Color.blue: return "blue";
        // error if a new enum member is added without a case
    }
}
```

## Bitwise Operations

Enums support bitwise operations:

```d
enum Flags { read = 1, write = 2, execute = 4 }

Flags f = Flags.read | Flags.write;
if (f & Flags.read) { /* has read permission */ }
```

The result type of bitwise operations on enums follows the enum's base type rules.

## Key Points

1. Named enums create distinct types; anonymous enums don't
2. Enum members are compile-time constants
3. Base type defaults to `int`
4. Type-safe: implicit cast to base type, but not back
5. Auto-increment values from previous member + 1
6. Use `final switch` for exhaustive matching
