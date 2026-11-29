# Structs, Unions

Whereas classes are reference types, structs and unions are value types. Structs are simple aggregations of data and their associated operations on that data.

```bnf
StructDeclaration:
    struct Identifier ;
    struct Identifier AggregateBody
    StructTemplateDeclaration
    AnonStructDeclaration

AnonStructDeclaration:
    struct AggregateBody
```

```bnf
UnionDeclaration:
    union Identifier ;
    union Identifier AggregateBody
    UnionTemplateDeclaration
    AnonUnionDeclaration

AnonUnionDeclaration:
    union AggregateBody
```

```bnf
AggregateBody:
    { DeclDefsopt }
```

The following example declares a struct type with a single integer field:

```d
struct S
{
    int i;
}

void main()
{
    S a;
    a.i = 3;

    S b = a; // copy a
    a.i++;
    assert(a.i == 4);
    assert(b.i == 3);
}
```

For local variables, a struct/union instance is allocated on the stack by default. To allocate on the heap, use `new`, which gives a pointer.

A struct can contain multiple fields which are stored sequentially. Conversely, multiple fields in a union use overlapping storage.

```d
union U
{
    ubyte i;
    char c;
}

void main()
{
    U u;
    u.i = 3;
    assert(u.c == '\x03');
    u.c++;
    assert(u.i == 4);
}
```

## Struct Contents

A struct definition can contain:

- Fields
- Static fields
- Anonymous Structs and Unions
- Member functions
  - static member functions
  - Constructors
  - Destructors
  - Invariants
  - Operator Overloading
- Alias This
- Other declarations

A struct is defined to not have an identity; that is, the implementation is free to make bit copies of the struct as convenient.

## Union Contents

A union definition can contain:

- Fields
- Static fields
- Anonymous Structs and Unions
- Member functions
  - static member functions
  - Constructors
  - Operator Overloading
- Alias This
- Other declarations

## Self-Referential Types

Structs and unions may not contain a non-static instance of themselves, however, they may contain a pointer to the same type.

```d
struct S
{
    S* ptr;     // OK
    S[] slice;  // OK

    S s;        // error
    S[2] array; // error

    static S global; // OK
}
```

## Field Layout

The non-static data members of a struct are called *fields*. Fields are laid out in lexical order. Fields are aligned according to the Align Attribute in effect. Unnamed padding is inserted between fields to align fields. There is no padding between the first field and the start of the object.

`extern(D)` structs with no fields of non-zero size (aka *Empty Structs*) have a size of one byte.

```d
extern(C) struct C {}
struct D {}

static assert(C.sizeof == 0);
static assert(D.sizeof == 1);
```

Non-static function-nested D structs, which access the context of their enclosing scope, have an extra field.

**Implementation Defined:**

1. The default layout of the fields of a struct is an exact match with the *associated C compiler*.
2. g++ and clang++ differ in how empty structs are handled.

**Undefined Behavior:**

1. The padding data can be accessed, but its contents are undefined.
2. Do not pass or return structs with no fields of non-zero size to `extern (C)` functions. According to C11 6.7.2.1p8 this is undefined behavior.

## Plain Old Data (POD)

A struct or union is *Plain Old Data* (POD) if it meets the following criteria:

1. it is static, or not nested
2. it has no postblits, copy constructors, destructors, or assignment operators
3. it has no fields that are themselves non-POD

**Best Practices:** Structs or unions that interface with C code should be POD.

## Opaque Declarations

Opaque struct and union declarations do not have an *AggregateBody*:

```d
struct S;
union U;
struct V(T);
union W(T);
```

The members are completely hidden to the user, and so the only operations on those types are ones that do not require any knowledge of the contents of those types. For example:

```d
struct S;
S.sizeof; // error, size is not known
S s;      // error, cannot initialize unknown contents
S* p;     // ok, knowledge of members is not necessary
```

**Best Practices:** They can be used to implement the PIMPL idiom.

## Default Initialization

Struct fields are by default initialized to whatever the *Initializer* for the field is, and if none is supplied, to the default initializer for the field's type.

```d
struct S { int a = 4; int b; }
S x; // x.a is set to 4, x.b to 0
```

The default initializers are evaluated at compile time.

## Struct Initializers

```bnf
StructInitializer:
    { StructMemberInitializersopt }

StructMemberInitializers:
    StructMemberInitializer
    StructMemberInitializer ,
    StructMemberInitializer , StructMemberInitializers

StructMemberInitializer:
    NonVoidInitializer
    Identifier : NonVoidInitializer
```

If a *StructInitializer* is supplied, each *StructMemberInitializer* initializes a matching field:

- A *StructMemberInitializer* using the *Identifier : NonVoidInitializer* syntax may appear in any order. The identifier must match a field name.
- If the first *StructMemberInitializer* does not specify an *Identifier*, it refers to the first field in the *StructDeclaration*.
- A subsequent *NonVoidInitializer* without an *Identifier* refers to the next field (in lexical order) after the one referred to in the previous *StructMemberInitializer*.

Any field not covered by a *StructMemberInitializer* is default initialized.

```d
struct S { int a, b, c, d = 7; }

S r;                          // r.a = 0, r.b = 0, r.c = 0, r.d = 7
S s = { a:1, b:2 };           // s.a = 1, s.b = 2, s.c = 0, s.d = 7
S t = { c:4, b:5, a:2, d:5 }; // t.a = 2, t.b = 5, t.c = 4, t.d = 5
S u = { 1, 2 };               // u.a = 1, u.b = 2, u.c = 0, u.d = 7
S v = { 1, d:3 };             // v.a = 1, v.b = 0, v.c = 0, v.d = 3
S w = { b:1, 3 };             // w.a = 0, w.b = 1, w.c = 3, w.d = 7
```

Initializing a field more than once is an error:

```d
S x = { 1, a:2 };  // error: duplicate initializer for field `a`
```

## Union Default Initialization

Unions are by default initialized to whatever the *Initializer* for the first field is, and if none is supplied, to the default initializer for the first field's type. If the union is larger than the first field, the remaining bits are set to 0.

```d
union U { int a = 4; long b; }
U x; // x.a is set to 4, x.b to an implementation-defined value
```

It is an error to supply initializers for members other than the first one.

```d
union V { int a; long b = 4; }     // error: union field `b` with default initialization `4` must be before field `a`
union W { int a = 4; long b = 5; } // error: overlapping default initialization for `a` and `b`
```

The default initializer is evaluated at compile time.

## Union Initializers

Unions are initialized similarly to structs, except that only one member initializer is allowed. If the member initializer does not specify an identifier, it will initialize the first member of the union.

```d
union U { int a; double b; }
U u = { 2 };       // u.a = 2
U v = { b : 5.0 }; // v.b = 5.0
```

```d
U w = { 2, 3 };    // error: overlapping initialization for field `a` and `b`
```

If the union is larger than the initialized field, the remaining bits are set to 0.

## Dynamic Initialization

The static initializer syntax can also be used to initialize non-static variables. The initializer need not be evaluable at compile time.

```d
struct S { int a, b, c, d = 7; }

void test(int i)
{
    S q = { 1, b:i }; // q.a = 1, q.b = i, q.c = 0, q.d = 7
}
```

Structs can be dynamically initialized from another value of the same type:

```d
struct S { int a; }
S t;      // default initialized
t.a = 3;
S s = t;  // s.a is set to 3
```

If the struct has a constructor, and the struct is initialized with a value that is of a different type, then the constructor is called:

```d
struct S
{
    int a;

    this(int v)
    {
        this.a = v;
    }
}

S s = 3; // sets s.a to 3 using S's constructor
```

If the struct does not have a constructor but `opCall` is overridden for the struct, and the struct is initialized with a value that is of a different type, then the `opCall` operator is called:

```d
struct S
{
    int a;

    static S opCall(int v)
    {
        S s;
        s.a = v;
        return s;
    }

    static S opCall(S v)
    {
        assert(0);
    }
}

S s = 3; // sets s.a to 3 using S.opCall(int)
S t = s; // sets t.a to 3, S.opCall(S) is not called
```

## Struct Literals

A struct literal consists of the name of the struct followed by a parenthesized named argument list:

```d
struct S { int x; float y; }

S s1 = S(1, 2); // set field x to 1, field y to 2
S s2 = S(y: 2, x: 1); // same as above
assert(s1 == s2);
```

If a struct has a constructor or a member function named `opCall`, then struct literals for that struct are not possible.

Struct literals are syntactically like function calls.

Arguments are assigned to fields as follows:

1. If the first argument has no name, it will be assigned to the struct field that is defined first lexically.
2. A named argument is assigned to the struct field with the same name. It is an error if no such field exists.
3. Any other argument is assigned to the next lexically defined struct field relative to the preceding argument's struct field. It is an error if no such field exists.
4. It is also an error to assign a field more than once.
5. Any fields not assigned a value are initialized with their respective default initializers.

If there is a union field in the struct, only one member of the union can be initialized inside a struct literal.

```d
struct S { int x = 1, y = 2, z = 3; }

S s0 = S(y: 5, 6, x: 4); // `6` is assigned to field `z`, which comes after `y`
assert(s0.z == 6);

S s1 = S(y: 5, z: 6);    // Field x is not assigned, set to default initializer `1`
assert(s1.x == 1);

//S s2 = S(y: 5, x: 4, 5); // Error: field `y` is assigned twice
```
