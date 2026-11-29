# Interfaces

An *Interface* describes a list of functions that a class which inherits from the interface must implement.

## Declaration

```d
interface I
{
    void foo();
}
```

## Basic Rules

- Interfaces cannot derive from classes; only from other interfaces
- Classes cannot derive from an interface multiple times
- An instance of an interface cannot be created
- Virtual interface member functions do not have implementations
- Static or final functions can have implementations

```d
interface I
{
    void bar();              // ok, no implementation
    static void foo() { }    // ok, static
    final void abc() { }     // ok, final
}
```

## Implementation

All virtual interface functions must be defined in a class that inherits from that interface:

```d
interface I
{
    void foo();
}

class A : I
{
    void foo() { }  // ok, provides implementation
}
```

A class that implements an interface can be implicitly converted to a reference to that interface:

```d
B b = new B();
I i = b;  // ok, B implements I
```

## Inheritance

Interfaces can be inherited from a base class, with interface functions overridden:

```d
interface I
{
    int foo();
}

class A : I
{
    int foo() { return 1; }
}

class B : A
{
    override int foo() { return 2; }
}

B b = new B();
I i = b;  // ok, B inherits A's I implementation
```

## Reimplementation

Interfaces can be reimplemented in derived classes. A reimplemented interface must implement all interface functions (doesn't inherit from super class):

```d
class B : A, I  // reimplementation
{
    override int foo() { return 2; }  // must provide
}
```

## Function Contracts

Interface member functions can have contracts even without a body. Contracts are inherited by implementing classes:

```d
interface I
{
    int foo(int i)
    in { assert(i > 7); }
    out (result) { assert(result & 1); }
}
```

## const/immutable Interfaces

If an interface has `const` or `immutable` storage class, all members are `const` or `immutable`. This storage class is not inherited.

## COM Interfaces

A COM interface derives from `core.sys.windows.com.IUnknown`:

```d
import core.sys.windows.windows;
import core.sys.windows.com;

interface IText : IUnknown
{
    void write();
}
```

COM interfaces differ from regular D interfaces:
- Derives from `IUnknown`
- Cannot be argument to `destroy()`
- References cannot be upcast/downcast (use `QueryInterface()`)
- Classes derived from COM interfaces are COM classes
- Default linkage for member functions is `extern(System)`
- First vtbl member is the first virtual function pointer (not InterfaceInfo)

## C++ Interfaces

Interfaces declared with C++ linkage:

```d
extern (C++) interface Ifoo
{
    void foo();
    void bar();
}
```

C++ interfaces differ from D interfaces:
- Cannot be argument to `destroy()`
- References cannot be upcast/downcast

## Best Practices

1. Use interfaces for polymorphic behavior without inheritance
2. Prefer composition over deep interface hierarchies
3. Use `final` or `static` for interface methods with implementations
4. Mark COM interface methods with appropriate linkage
5. Use contracts to document expected pre/post conditions
