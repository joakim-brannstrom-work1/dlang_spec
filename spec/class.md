# Classes

Classes are the object-oriented foundation of D. They provide encapsulation, inheritance, and polymorphism. D uses single class inheritance extended with interfaces. All classes inherit from `Object`, the root of the class hierarchy. Class objects are instantiated by reference only.

## Class Declaration

```d
class Foo { ... members ... }
class B : A { }  // B inherits from A
class C : A, I1, I2 { }  // one superclass, multiple interfaces
```

If no superclass is specified, the class inherits from `Object`. The superclass must come before any interfaces in the base class list. Multiple class inheritance is not supported, but multiple interfaces are allowed.

## Class Members

A class can contain:
- A super class
- Interfaces
- Dynamic and static fields
- Nested classes
- Member functions (static, virtual, constructors, destructors)
- Class invariants
- Operator overloads
- Other declarations

Access to class members is controlled by [visibility attributes](../spec/attribute.html#visibility_attributes). The default is `public`.

Members are accessed with the `.` operator. Base class members can be accessed via `BaseClass.member`:

```d
class A { int a; int a2; }
class B : A { int a; }

void foo(B b)
{
    b.a = 3;   // accesses B.a
    b.A.a = 5; // accesses A.a
}
```

The compiler may reorder class fields for optimal packing. For explicit field layout control, use structs/unions instead.

## Class Properties

| Property | Description |
|---|---|
| `.tupleof` | Symbol sequence of non-static fields (excludes hidden/base fields) |
| `.classinfo` | Runtime type information |
| `.outer` | For nested classes: parent instance or function context pointer |

### `.tupleof`

Provides access to all non-static fields as a tuple. On an instance, it yields an lvalue sequence:

```d
class Foo { int x; long y; }

auto foo = new Foo;
foo.tupleof[0] = 1;  // set x
foo.tupleof[1] = 2;  // set y
bar.tupleof = foo.tupleof;  // copy all fields
```

Not available for `extern(Objective-C)` classes.

## Hidden Members

`.__vptr` and `.__monitor` provide access to the vtable and monitor but should not be used in user code.

`.offsetof` gives the byte offset of a field from the start of the class instance. Not available for `extern(Objective-C)` classes.

## Member Functions

Non-static member functions have a hidden `this` parameter for accessing class members. They can have attributes `const`, `immutable`, `shared`, `inout`, `scope`, or `return scope`, which apply to the `this` parameter:

```d
class C
{
    int a;
    void foo() const { a = 3; } // error, 'this' is const
}
```

### Synchronized Methods

Individual methods can be marked `synchronized`. A `synchronized class` makes all member functions implicitly synchronized. Static synchronized functions lock on the classinfo object; non-static ones lock on the instance monitor.

## Constructors

### Base Class Construction

Call the base constructor with `super`:

```d
class A { this(int y) { } }
class B : A
{
    this() { super(3); }  // calls A.this(3)
}
```

### Delegating Constructors

A constructor can call another constructor of the same class:

```d
class C
{
    this() { ... }
    this(int i) { this(); }  // delegating call
}
```

### Implicit Default Constructor

If no constructor is defined but the base has one, a default `this() { }` is generated. If no delegating or `super` call appears and the base has a nullary constructor, `super()` is inserted at the beginning.

### Object Creation

Instances are created with `new`:

```d
A a = new A(3);
```

`scope` class instances are allocated on the stack.

**Construction steps:**
1. Storage is allocated (throws `OutOfMemoryError` on failure)
2. Raw data is initialized; vtable pointer is assigned
3. Matching constructor is called
4. Base class default constructor is called (if no delegating call)
5. Constructor body executes
6. Class invariant is checked (if enabled)

### Constructor Attributes

Constructors can be `const`, `immutable`, or `shared`. Creation of qualified objects is restricted to matching constructors:

```d
class C { this(); }
C m = new C();           // mutable
const C c2 = new const C();  // const
// immutable C i = new immutable C(); // error: no immutable constructor
```

### Pure Constructors

If a constructor is `pure`, the created object is unique and implicitly convertible to any qualifier.

### Field Initialization

The first assignment to a field in a constructor is its initialization. Subsequent assignments use `opAssign` if available. Immutable fields must be initialized on all code paths, and not in loops or after labels. Fields with disabled default construction must be explicitly initialized.

## Destructors

```d
class Foo
{
    ~this() { /* cleanup */ }
}
```

Destructors are called when:
- The GC deletes the object
- A `scope` class instance goes out of scope
- `destroy(obj)` is called explicitly

Key rules:
- Only one destructor per class
- No parameters or attributes
- Always virtual
- Super class destructor is called automatically
- The GC does not guarantee all destructors run

## Static Constructors and Destructors

### Static Constructor (`static this()`)

Initializes thread-local data before `main()` and on thread startup. Used for static class members that cannot be computed at compile time.

- Empty parameter list
- Executed in lexical order; imported modules run first
- `static` must appear immediately before `this()`

### Static Destructor (`static ~this()`)

Called on thread termination if the static constructor completed successfully. Called in reverse order of constructors.

### Shared Static Constructors/Destructors

`shared static this()` and `shared static ~this()` run before/after all thread-local constructors/destructors, for shared global data initialization.

## Class Invariants

Invariants specify relationships that must hold for a valid class instance:

```d
class Date
{
    this(int d, int h) { day = d; hour = h; }

    invariant
    {
        assert(1 <= day && day <= 31);
        assert(0 <= hour && hour < 24);
    }

    private:
        int day;
        int hour;
}
```

**Execution order for public methods:** preconditions → invariant → body → invariant → postconditions.

- Base class invariants run before derived
- Multiple invariants run in lexical order
- Invariants hold at constructor exit and destructor entry
- Cannot call public/exported non-static methods from within an invariant
- Execution may be disabled via compiler switch

## Scope Classes

`scope class` is deprecated. See `scope` class instances in the attribute spec for the modern approach.

## Abstract Classes

A class with `abstract` virtual members is abstract and cannot be instantiated:

```d
class C { abstract void f(); }
auto c = new C; // error: C is abstract

class E : C { override void f() {} }
auto e = new E; // OK
```

Abstract methods can have bodies to provide base class functionality via `super.foo()`. A class can also be declared `abstract` directly.

## Final Classes

`final class` cannot be subclassed. All methods of a final class are implicitly `final`.

## Nested Classes

A class declared inside a function or another class:

```d
class Outer
{
    int m;
    class Inner
    {
        int foo() { return m; }  // accesses Outer's m
    }
}
```

### Static Nested Classes

`static class` cannot access enclosing scope's local variables or `this`:

```d
class Outer
{
    int m;
    static int n;
    static class Inner
    {
        int foo() { return n; }  // OK: n is static
        // return m; // Error: needs this
    }
}
```

### Context Pointer

Non-static nested classes have a hidden context pointer (enclosing `this` or function frame). They can only be instantiated when the context is available:

```d
void main()
{
    Outer o = new Outer;
    // Outer.Inner oi = new Outer.Inner; // Error: no 'this'
    Outer.Inner oi = o.new Inner;  // OK: explicit this
}
```

### `.outer` Property

For a nested class instance, `.outer` provides the enclosing class's `this` reference, or a `void*` to the enclosing function frame if no parent class exists.
