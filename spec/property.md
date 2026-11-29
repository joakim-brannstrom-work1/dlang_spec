# Properties

## Common Properties

Every symbol, type, and expression has properties that can be queried:

| **Property**                                                                       | **Description**                                              |
|------------------------------------------------------------------------------------|--------------------------------------------------------------|
| [`.mangleof`](#mangleof) | string representing the ‘mangled’ representation of the type |
| [`.stringof`](#stringof) | string representing the source representation of the type    |

| **Expression**                                                             | **Value**                 |
|----------------------------------------------------------------------------|---------------------------|
| `int.mangleof`   | yields the string "i"     |
| `int.stringof`   | yields the string "int"   |
| `(1+2).stringof` | yields the string "1 + 2" |

Examples

## Type Properties

Every type has properties that can be queried. Every expression also has
these properties, which are equivalent to the properties of the
expression's type. These properties are:

| **Property**                                                                     | **Description** |
|----------------------------------------------------------------------------------|-----------------|
| [`.init`](#init)       | initializer     |
| [`.sizeof`](#sizeof)   | size in bytes   |
| [`.alignof`](#alignof) | alignment size  |

| **Expression**                                                         | **Value**                      |
|------------------------------------------------------------------------|--------------------------------|
| `int.init`   | yields 0                       |
| `int.sizeof` | yields 4                       |
| `(3).sizeof` | yields 4 (because 3 is an int) |

Examples

## Numeric Properties

| **Property**                                                     | **Description** |
|------------------------------------------------------------------|-----------------|
| `.max` | maximum value   |
| `.min` | minimum value   |

Properties for Integral Types

| **Expression**                                                        | **Value**                                                               |
|-----------------------------------------------------------------------|-------------------------------------------------------------------------|
| `byte.min`  | yields `-128` |
| `ubyte.max` | yields `255`  |

Examples

| **Property**                                                            | **Description**                                                                                                                                        |
|-------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| `.infinity`   | infinity value                                                                                                                                         |
| `.nan`        | NaN - [Not a Number](https://en.wikipedia.org/wiki/NaN) value (other NaN values can be produced)                                                       |
| `.dig`        | number of decimal digits of precision                                                                                                                  |
| `.epsilon`    | smallest increment to the value 1                                                                                                                      |
| `.mant_dig`   | number of bits in mantissa                                                                                                                             |
| `.max_10_exp` | maximum int value such that 10<sup>`max_10_exp`</sup> is representable                       |
| `.max_exp`    | maximum int value such that 2<sup>`max_exp-1`</sup> is representable                         |
| `.min_10_exp` | minimum int value such that 10<sup>`min_10_exp`</sup> is representable as a normalized value |
| `.min_exp`    | minimum int value such that 2<sup>`min_exp-1`</sup> is representable as a normalized value   |
| `.max`        | largest representable value that's not infinity                                                                                                        |
| `.min_normal` | smallest representable normalized value that's not 0                                                                                                   |

Properties for Floating Point Types

| **Expression**                                                         | **Value**                           |
|------------------------------------------------------------------------|-------------------------------------|
| `float.nan`  | yields the floating point NaN value |
| `(2.5F).nan` | yields the floating point NaN value |

Examples

| **Property**                                                    | **Description** |
|-----------------------------------------------------------------|-----------------|
| `.re` | real part       |
| `.im` | imaginary part  |

Additional Properties for Complex Floating Point Types

## Derived Type Properties

See:

- [Array Properties](../spec/arrays.html#array-properties)
- [Associative Array Properties](../spec/hash-map.html#properties)
- [Vector Properties](../spec/simd.html#properties)

## User-Defined Type Properties

See:

- [Class Properties](../spec/class.html#class_properties)
- [Enum Properties](../spec/enum.html#enum_properties)
- [Struct Properties](../spec/struct.html#struct_properties)

## .init Property

`.init`
produces a constant expression that is the default initializer. If
applied to a type, it is the default initializer for that type. If
applied to a variable or field, it is the default initializer for that
variable or field's type. The default values for different kinds of
types are described below:

| **Type**                                                          | **`.init` Value** |
|-------------------------------------------------------------------|-----------------------------------------------------------------------------|
| `char`  | `'\xff'`          |
| `dchar` | `'\xffff'`        |
| `wchar` | `'\xffff'`        |
| Enum                                                              | first member value                                                          |
| Integers                                                          | `0`               |
| Floating Point                                                    | NaN                                                                         |
| Reference Types                                                   | `null`            |
| Structs                                                           | each [field's default value](../spec/struct.html#default_struct_init)       |
| Unions                                                            | first member value                                                          |

**Rationale:** Where possible, the default value for a type is an
invalid value.

``` d_code
int a;
int b = 1;

static assert(int.init == 0);
static assert(a.init == 0);
static assert(b.init == 0);

struct Foo
{
    int a;
    int b = 7;
}

static assert(Foo.init.a == 0);
static assert(Foo.init.b == 7);
```

### `.init` vs Default Construction

Note that
`.init`
produces a default initialized object, not a default constructed one. If
there is a default constructor for an object, it may produce a different
value.

1.  If `T` is
    a nested struct, the context pointer in
    `T.init`
    is `null`.
2.  If `T` is
    a struct which has
    `@disable this();`,
    `T.init`
    might return a logically incorrect object.

## .stringof Property

`.stringof`
produces a constant string that is the source representation of its
prefix. If applied to a type, it is the string for that type. If applied
to an expression, it is the source representation of that expression.
The expression will not be evaluated.

``` d_code
module test;
import std.stdio;

struct Dog { }

enum Color { Red }

int i = 4;

void main()
{
    writeln((1+2).stringof);       // "1 + 2"
    writeln(test.stringof);        // "module test"
    writeln(Dog.stringof);         // "Dog"
    writeln(int.stringof);         // "int"
    writeln((int*[5][]).stringof); // "int*[5][]"
    writeln(Color.Red.stringof);   // "Red"
    writeln((5).stringof);         // "5"

    writeln((++i).stringof);       // "i += 1"
    assert(i == 4);                // `++i` was not evaluated
}
```

**Implementation Defined:** The string representation for a type or
expression can vary.

**Best Practices:** Do not use
`.stringof`
for code generation. Instead use the
[identifier](../spec/traits.html#identifier) trait, or one of the Phobos
helper functions such as
[`std.traits.fullyQualifiedName`](../phobos/std_traits.html#.fullyQualifiedName).

## .sizeof Property

`e.sizeof`
gives the size in bytes of the expression
`e`.

When getting the size of a member, it is not necessary for there to be a
*this* object:

``` d_code
struct S
{
    int a;
}

static assert(S.a.sizeof == 4);
static assert(Object.sizeof == (void*).sizeof);
```

`.sizeof`
applied to a class object returns the size of the class reference, not
the class instantiation.

See also:
[`__traits(classInstanceSize)`](../spec/traits.html#classInstanceSize).

## .alignof Property

`.alignof`
gives the aligned size of an expression or type. For example, an aligned
size of 1 means that it is aligned on a byte boundary, 4 means it is
aligned on a 32 bit boundary.

See [the
`align`
attribute](../spec/attribute.html#align) for an example.

**Implementation Defined:** the actual aligned size.

**Best Practices:** Be particularly careful when laying out an object
that must line up with an externally imposed layout. Data misalignment
can result in particularly pernicious bugs. It's often worth putting in
an `assert` to
assure it is correct.

## .mangleof Property

Mangling refers to how a symbol is represented in text form in the
generated object file.
`.mangleof`
returns a string literal of the representation of the type or symbol it
is applied to. The mangling of types and symbols with D linkage is
defined by [Name Mangling](../spec/abi.html#name_mangling).

**Implementation Defined:**

1.  whether a leading underscore is added to a symbol
2.  the mangling of types and symbols with non-D linkage. For C and C++
    linkage, this will typically match what the associated C or C++
    compiler does.

## .classinfo Property

`.classinfo`
provides information about the dynamic type of a class object. It
returns a reference to type
[`object.TypeInfo_Class`](../phobos/object.html).

`.classinfo`
applied to an interface gives the information for the interface, not the
class it might be an instance of.

## .tupleof Property

`.tupleof`
provides a symbol sequence of all the non-static fields in a struct or
class. The order of the fields in the tuple matches the order in which
the fields are declared.

For classes, hidden fields and fields of the base class are excluded.

A common use case is to iterate over the fields with a
`foreach`
loop.

``` d_code
struct Vector3
{
    int x, y, z;
}

void test()
{
    Vector3 v = Vector3(5, 10, 15);
    float sum = 0;
    foreach(num; v.tupleof)
    {
        sum+= num;
    }
    writeln(sum); //30
}
```

## User-Defined Properties

User-defined properties can be created using [Property
Functions](function.html#property-functions).
