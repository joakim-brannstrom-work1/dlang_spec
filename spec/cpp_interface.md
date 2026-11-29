# Interfacing to C++

This document specifies how to interface with C++ directly.

It is also possible to indirectly interface with C++ code, either
through a [C interface](../spec/interfaceToC.html) or a COM interface.

## The General Idea

Being 100% compatible with C++ means more or less adding a fully
functional C++ compiler front end to D. Anecdotal evidence suggests that
writing such is a minimum of a 10 man-year project, essentially making a
D compiler with such capability unimplementable. Other languages looking
to hook up to C++ face the same problem, and the solutions have been:

1.  Support the COM interface (but that only works for Windows).
2.  Laboriously construct a C wrapper around the C++ code.
3.  Use an automated tool such as SWIG to construct a C wrapper.
4.  Reimplement the C++ code in the other language.
5.  Give up.

D takes a pragmatic approach that assumes a couple modest accommodations
can solve a significant chunk of the problem:

- matching C++ name mangling conventions
- matching C++ function calling conventions
- matching C++ virtual function table layout for single inheritance

## Platform-Compiler Support

- On Windows, prefer linking D code to MSVC compiled binaries.
- On Linux, linking to both GCC and Clang compiled binaries is
  supported.
- On MacOS, prefer linking to Clang compiled binaries.

## Global Functions

C++ global functions, including those in namespaces, can be declared and
called in D, or defined in D and called in C++.

### Calling C++ Global Functions from D

Given a C++ function in a C++ source file:

``` cppcode
#include <iostream>

using namespace std;

int foo(int i, int j, int k)
{
    cout << "i = " << i << endl;
    cout << "j = " << j << endl;
    cout << "k = " << k << endl;

    return 7;
}
```

In the corresponding D code,
`foo` is
declared as having C++ linkage and function calling conventions:

``` d_code
extern (C++) int foo(int i, int j, int k);
```

and then it can be called within the D code:

``` d_code
extern (C++) int foo(int i, int j, int k);

void main()
{
    foo(1, 2, 3);
}
```

Compiling the two files, the first with a C++ compiler, the second with
a D compiler, linking them together, and then running it yields:

``` console
> g++ -c foo.cpp
> dmd bar.d foo.o -L-lstdc++ && ./bar
i = 1
j = 2
k = 3
```

There are several things going on here:

- D understands how C++ function names are "mangled" and the correct C++
  function call/return sequence.
- Because modules are not part of C++, each function with C++ linkage in
  the global namespace must be globally unique within the program.
- There are no
  `__cdecl`,
  `__far`,
  `__stdcall`,
  `__declspec`,
  or other such nonstandard C++ extensions in D.
- There are no volatile type modifiers in D.
- Strings are not 0 terminated in D. See "Data Type Compatibility" for
  more information about this. However, string literals in D are 0
  terminated.

### Calling Global D Functions From C++

To make a D function accessible from C++, give it C++ linkage:

``` d_code
import std.stdio;

extern (C++) int foo(int i, int j, int k)
{
    writefln("i = %s", i);
    writefln("j = %s", j);
    writefln("k = %s", k);
    return 1;
}

extern (C++) void bar();

void main()
{
    bar();
}
```

The C++ end looks like:

``` cppcode
int foo(int i, int j, int k);

void bar()
{
    foo(6, 7, 8);
}
```

Compiling, linking, and running produces the output:

``` console
> dmd -c foo.d
> g++ bar.cpp foo.o -lphobos2 -pthread -o bar && ./bar
i = 6
j = 7
k = 8
```

## C++ Namespaces

C++ symbols that reside in namespaces can be accessed from D. A
[namespace](attribute.html#namespace) can be added to the
`extern (C++)`
[LinkageAttribute](attribute.html#linkage):

``` d_code
extern (C++, N) int foo(int i, int j, int k);

void main()
{
    N.foo(1, 2, 3);   // foo is in C++ namespace 'N'
}
```

C++ can open the same namespace in the same file and multiple files. In
D, this can be done as follows:

``` d_code
module ns;
extern (C++, `ns`)
{
    int foo() { return 1; }
}
```

Any expression that resolves to either a tuple of strings or an empty
tuple is accepted. When the expression resolves to an empty tuple, it is
equivalent to
`extern (C++)`

``` d_code
extern(C++, (expression))
{
    int bar() { return 2; }
}
```

or in multiple files, by organizing them in a package consisting of
several modules:

``` d_code
ns/
|-- a.d
|-- b.d
|-- package.d
```

File `ns/a.d`:

``` d_code
module a; extern (C++, `ns`) { int foo() { return 1; } }
```

File `ns/b.d`:

``` d_code
module b; extern (C++, `ns`) { int bar() { return 2; } }
```

File
`ns/package.d`:

``` d_code
module ns;
public import a, b;
```

Then import the package containing the extern C++ declarations as
follows:

``` d_code
import ns;
static assert(foo() == 1 && bar() == 2);
```

Note that the
`extern (C++,`ns`)`
linkage attribute affects only the ABI (name mangling and calling
convention) of these declarations. Importing them follows the usual [D
module import semantics](spec/module.html).

Alternatively, the non-string form can be used to introduce a scope.
Note that the enclosing module already provides a scope for the symbols
declared in the namespace. This form does not allow closing and
reopening the same namespace with in the same module. That is:

``` d_code
module a; extern (C++, ns1) { int foo() { return 1; } }
```

``` d_code
module b; extern (C++, ns1) { int bar() { return 2; } }
```

``` d_code
import a, b;
static assert(foo() == 1 && bar() == 2);
```

works, but:

``` d_code
extern (C++, ns1) { int foo() { return 1; } }
extern (C++, ns1) { int bar() { return 2; } }
```

does not. Additionally, aliases can be used to avoid collision of
symbols:

``` d_code
module a; extern (C++, ns) { int foo() { return 1; } }
```

``` d_code
module b; extern (C++, ns) { int bar() { return 2; } }
```

``` d_code
module ns;
import a, b;
alias foo = a.ns.foo;
alias bar = b.ns.bar;
```

``` d_code
import ns;
static assert(foo() == 1 && bar() == 2);
```

## Classes

C++ classes can be declared in D by using the
`extern (C++)`
attribute on
`class`,
`struct` and
`interface`
declarations.
`extern (C++)`
interfaces have the same restrictions as D interfaces, which means that
Multiple Inheritance is supported to the extent that only one base class
can have member fields.

`extern (C++)`
structs do not support virtual functions but can be used to map C++
value types.

Unlike classes and interfaces with D linkage,
`extern (C++)`
classes and interfaces are not rooted in
`Object` and
cannot be used with
`typeid`.

D structs and classes have different semantics whereas C++ structs and
classes are basically the same. The use of a D struct or class depends
on the C++ implementation and not on the used C++ keyword.

- If the C++ implementation has one or more
  `virtual`
  member functions (including inherited member functions), it should be
  declared as an
  `extern(C++) class` in D.
- If the C++ implementation does not have any
  `virtual`
  member functions (including inherited member functions), it should be
  declared as an
  `extern(C++) struct` in D.

When mapping a D
`class` onto a
C++ `struct`,
use `extern(C++, struct)` to avoid linking problems with C++ compilers (notably
MSVC) that distinguish between C++'s
`class` and
`struct` when
mangling. Conversely, use
`extern(C++, class)` to map a D
`struct` onto
a C++ `class`.

`extern(C++, class)` and
`extern(C++, struct)` can be combined with C++ namespaces:

``` d_code
extern (C++, struct) extern (C++, foo)
class Bar
{
}
```

### Using C++ Classes From D

The following example shows binding of a pure virtual function, its
implementation in a derived class, a non-virtual member function, and a
member field:

``` cppcode
#include <iostream>

using namespace std;

class Base
{
    public:
        virtual void print3i(int a, int b, int c) = 0;
};

class Derived : public Base
{
    public:
        int field;
        Derived(int field) : field(field) {}

        void print3i(int a, int b, int c)
        {
            cout << "a = " << a << endl;
            cout << "b = " << b << endl;
            cout << "c = " << c << endl;
        }

        int mul(int factor);
};

int Derived::mul(int factor)
{
    return field * factor;
}

Derived *createInstance(int i)
{
    return new Derived(i);
}

void deleteInstance(Derived *&d)
{
    delete d;
    d = 0;
}
```

We can use it in D code like:

``` d_code
extern(C++)
{
    abstract class Base
    {
        void print3i(int a, int b, int c);
    }

    class Derived : Base
    {
        int field;
        @disable this();
        override void print3i(int a, int b, int c);
        final int mul(int factor);
    }

    Derived createInstance(int i);
    void deleteInstance(ref Derived d);
}

void main()
{
    import std.stdio;

    auto d1 = createInstance(5);
    writeln(d1.field);
    writeln(d1.mul(4));

    Base b1 = d1;
    b1.print3i(1, 2, 3);

    deleteInstance(d1);
    assert(d1 is null);

    auto d2 = createInstance(42);
    writeln(d2.field);

    deleteInstance(d2);
    assert(d2 is null);
}
```

Compiling, linking, and running produces the output:

``` console
> g++ base.cpp
> dmd main.d base.o -L-lstdc++ && ./main
5
20
a = 1
b = 2
c = 3
42
```

Note how in the above example, the constructor is not bindable and is
instead disabled on the D side; an alternative would be to reimplement
the constructor in D. See the [section below on lifetime
management](../spec/cpp_interface.html#lifetime-management) for more
information.

### Using D Classes From C++

Given D code like:

``` d_code
extern (C++) int callE(E);

extern (C++) interface E
{
    int bar(int i, int j, int k);
}

class F : E
{
    extern (C++) int bar(int i, int j, int k)
    {
        import std.stdio : writefln;
        writefln("i = %s", i);
        writefln("j = %s", j);
        writefln("k = %s", k);
        return 8;
    }
}

void main()
{
    F f = new F();
    callE(f);
}
```

The C++ code to access it looks like:

``` cppcode
class E
{
  public:
    virtual int bar(int i, int j, int k);
};

int callE(E *e)
{
    return e->bar(11, 12, 13);
}
```

``` console
> dmd -c base.d
> g++ klass.cpp base.o -lphobos2 -pthread -o klass && ./klass
i = 11
j = 12
k = 13
```

## Structs

C++ allows a struct to inherit from a base struct. This is done in D
using `alias this`:

``` d_code
struct Base { ... members ... };

struct Derived
{
    Base base;       // make it the first field
    alias base this;

    ... members ...
}
```

In both C++ and D, if a struct has zero fields, the struct still has a
size of 1 byte. But, in C++ if the struct with zero fields is used as a
base struct, its size is zero (called the [Empty Base
Optimization](https://en.cppreference.com/w/cpp/language/ebo)). There
are two methods for emulating this behavior in D. The first forwards
references to a function returning a faked reference to the base:

``` d_code
struct Base { ... members ... };

struct DerivedStruct
{
    static if (Base.tupleof.length > 0)
        Base base;
    else
        ref inout(Base) base() inout
        {
            return *cast(inout(Base)*)&this;
        }
    alias base this;

    ... members ...
}
```

The second makes use of template mixins:

``` d_code
mixin template BaseMembers()
{
    void memberFunction() { ... }
}

struct Base
{
    mixin BaseMembers!();
}

struct Derived
{
    mixin BaseMembers!();

    ... members ...
}
```

Note that the template mixin is evaluated in the context of its
instantiation, not declaration. If this is a problem, the template mixin
can use local imports, or have the member functions forward to the
actual functions.

## C++ Templates

C++ function and type templates can be bound by using the
`extern (C++)`
attribute on a function or type template declaration.

Note that all instantiations used in D code must be provided by linking
to C++ object code or shared libraries containing the instantiations.

For example:

``` cppcode
#include <iostream>

template<class T>
struct Foo
{
    private:
    T field;

    public:
    Foo(T t) : field(t) {}
    T get();
    void set(T t);
};

template<class T>
T Foo<T>::get()
{
    return field;
}

template<class T>
void Foo<T>::set(T t)
{
    field = t;
}

Foo<int> makeIntFoo(int i)
{
    return Foo<int>(i);
}

Foo<char> makeCharFoo(char c)
{
    return Foo<char>(c);
}

template<class T>
void increment(Foo<T> &foo)
{
    foo.set(foo.get() + 1);
}

template<class T>
void printThreeNext(Foo<T> foo)
{
    for(size_t i = 0; i < 3; ++i)
    {
        std::cout << foo.get() << std::endl;
        increment(foo);
    }
}

// The following two functions ensure that the required instantiations of
// printThreeNext are provided by this code module
void printThreeNexti(Foo<int> foo)
{
    printThreeNext(foo);
}

void printThreeNextc(Foo<char> foo)
{
    printThreeNext(foo);
}
```

``` d_code
extern(C++):
struct Foo(T)
{
    private:
    T field;

    public:
    @disable this();
    T get();
    void set(T t);
}

Foo!int makeIntFoo(int i);
Foo!char makeCharFoo(char c);
void increment(T)(ref Foo!T foo);
void printThreeNext(T)(Foo!T foo);

extern(D) void main()
{
    auto i = makeIntFoo(42);
    assert(i.get() == 42);
    i.set(1);
    increment(i);
    assert(i.get() == 2);

    auto c = makeCharFoo('a');
    increment(c);
    assert(c.get() == 'b');

    c.set('A');
    printThreeNext(c);
}
```

Compiling, linking, and running produces the output:

``` console
> g++ -c template.cpp
> dmd main.d template.o -L-lstdc++ && ./main
A
B
C
```

## Function Overloading

C++ and D follow different rules for function overloading. D source
code, even when calling
`extern (C++)`
functions, will still follow D overloading rules.

## Memory Allocation

C++ code explicitly manages memory with calls to
`::operator new()` and
`::operator delete()`. D's
`new` operator
allocates memory using the D garbage collector, so no explicit delete is
necessary. D's
`new` operator
is not compatible with C++'s
`::operator new` and
`::operator delete`. Attempting to allocate memory with D's
`new` and
deallocate with C++
`::operator delete` will result in miserable failure.

D can explicitly manage memory using a variety of library tools, such as
with
[`std.experimental.allocator`](../phobos/std_experimental_allocator.html).
Additionally,
`core.stdc.stdlib.malloc`
and
`core.stdc.stdlib.free`
can be used directly for connecting to C++ functions that expect
`malloc`'d
buffers.

If pointers to memory allocated on the D garbage collector heap are
passed to C++ functions, it's critical to ensure that the referenced
memory will not be collected by the D garbage collector before the C++
function is done with it. This is accomplished by:

- Making a copy of the data using
  [`std.experimental.allocator`](../phobos/std_experimental_allocator.html)
  or
  `core.stdc.stdlib.malloc`
  and passing the copy instead.
- Leaving a pointer to it on the stack (as a parameter or automatic
  variable), as the garbage collector will scan the stack.
- Leaving a pointer to it in the static data segment, as the garbage
  collector will scan the static data segment.
- Registering the pointer with the garbage collector using the
  `core.memory.GC.addRoot`
  or
  `core.memory.GC.addRange`
  functions.

An interior pointer to the allocated memory block is sufficient to let
the GC know the object is in use; i.e. it is not necessary to maintain a
pointer to the *beginning* of the allocated memory.

The garbage collector does not scan the stacks of threads not registered
with the D runtime, nor does it scan the data segments of shared
libraries that aren't registered with the D runtime.

## Data Type Compatibility

D And C++ Type Equivalence

**D type**

**C++ type**

**void**

**void**

**byte**

**signed char**

**ubyte**

**unsigned char**

**char**

**char** (chars are unsigned in D)

`core.stdc.stddef.wchar_t`

`wchar_t`

**short**

**short**

**ushort**

**unsigned short**

**int**

**int**

**uint**

**unsigned**

**long**

**long** if it is 64 bits wide, otherwise **long long**

**ulong**

**unsigned long** if it is 64 bits wide, otherwise **unsigned long
long**

`core.stdc.config.cpp_long`

**long**

`core.stdc.config.cpp_ulong`

**unsigned long**

**float**

**float**

**double**

**double**

**real**

**long double**

`extern (C++)`
**struct**

**struct** or **class** without virtual member functions

`extern (C++)`
**class**

**struct** or **class** with virtual member functions

`extern (C++)`
**interface**

**struct** or **class** with no member fields

**union**

**union**

**enum**

**enum**

*type***\***

*type* **\***

**ref** *type* (in parameter lists only)

*type* `&`

*type***\[***dim***\]**

*type***\[***dim***\]** for a variable/field declaration, or [use
`ref` for
function parameter](../spec/interfaceToC.html#passing_d_array)

*type***\[***dim***\]\***

*type***(\*)\[***dim***\]**

*type***\[\]**

no `extern (C++)` equivalent, [see below](#dynamic-arrays)

*type***\[***type***\]**

no equivalent

*type* **function(***parameters***)**

*type***(\*)(***parameters***)**

*type* **delegate(***parameters***)**

no equivalent

These equivalents hold when the D and C++ compilers used are companions
on the host platform.

### Dynamic Arrays

These are not supported for
`extern (C++)`. For
`extern (C)`,
they are equivalent to a struct template. For example:

``` d_code
extern (C) const(char)[] slice;
```

`dmd -HC`
generates the following C++ declaration:

``` d_code
extern "C" _d_dynamicArray< const char > slice;
```

`_d_dynamicArray`
is generated as follows:

``` d_code
/// Represents a D [] array
template<typename T>
struct _d_dynamicArray final
{
    size_t length;
    T *ptr;

    _d_dynamicArray() : length(0), ptr(NULL) { }

    _d_dynamicArray(size_t length_in, T *ptr_in)
        : length(length_in), ptr(ptr_in) { }

    T& operator[](const size_t idx) {
        assert(idx < length);
        return ptr[idx];
    }

    const T& operator[](const size_t idx) const {
        assert(idx < length);
        return ptr[idx];
    }
};
```

## Packing and Alignment

D structs and unions are analogous to C's.

C code often adjusts the alignment and packing of struct members with a
command line switch or with various implementation specific \#pragmas. D
supports explicit alignment attributes that correspond to the C
compiler's rules. Check what alignment the C code is using, and
explicitly set it for the D struct declaration.

D supports bitfields in the standard library: see
[`std.bitmanip.bitfields`](../phobos/std_bitmanip.html#.bitfields).

## Lifetime Management

C++ constructors, copy constructors, move constructors and destructors
cannot be called directly in D code, and D constructors, postblit
operators and destructors cannot be directly exported to C++ code.
Interoperation of types with these special operators is possible by
either 1) disabling the operator in the client language and only using
it in the host language, or 2) faithfully reimplementing the operator in
the client language. With the latter approach, care needs to be taken to
ensure observable semantics remain the same with both implementations,
which can be difficult, or in some edge cases impossible, due to
differences in how the operators work in the two languages. For example,
in D all objects are movable and there is no move constructor.

## Operator Overloading

D's operator overloading is primarily involved with overloading its
unary and binary operators including the increment, index, slice, cast,
function call, comparison operator etc. Overloads of these operators
that exist in C++ can be directly called from D provided the D operator
and its C++ counterpart semantically agree. Below is a simple use case
involving the assignment, index, and function call operator overloads
interoperating between D and C++.

In a foo.cpp file:

``` cppcode
#include <iostream>

class A
{
public:
    int a;
    int b;
    int buffer[3];
    A()
    {
        a = 0;
        b = 0;
    }
    A(int a, int b);
    A& operator=(const A& obj); //overloading the assignment operator
    void operator()(int a, int b, int c); // overloading the call operator
    int& operator[](int value); // overloading the index operator
    void printbuffer();
};

A::A(int a, int b)
{
    this->a = a;
    this->b = b;
}

A& A::operator=(const A& obj)
{
    a = obj.a;
    b = obj.b;
    return *this;
}

void A::operator()(int a, int b, int c)
{
    std::cout << "value of a is "<< a << std::endl;
    std::cout << "value of b is "<< b << std::endl;
    std::cout << "value of c is "<< c << std::endl;
}

int& A::operator[](int value)
{
    return buffer[value];
}

void A::printbuffer()
{
    for (int i = 0; i < 3; i++)
    {
        std::cout << "the buffer numbers of index "<< i << " is "<< buffer[i] << std:: endl;
    }
}
```

In a bar.d file:

``` d_code
import std.stdio;

extern(C++) struct A
{
    int a;
    int b;
    int[3] buffer;
    this(int a, int b);
    ref A opAssign(ref const A); // links with A::operator=
    void opCall(int a, int b, int c); // links with A::operator()
    ref int opIndex(int value); // links with A::operator[]
    void printbuffer();
}

void main()
{
    auto obj1 = A(1, 3);
    auto obj2 = A(13, 43);
    obj2 = obj1; // opAssign called here
    writeln("obj2's a is ", obj2.a);
    writeln("obj2's b is ", obj2.b);
    obj2(20, 40, 60);
    obj2[0] = 30;
    obj2[1] = 60;
    obj2[2] = 90;
    obj2.printbuffer();
}
```

Compiling, linking, and running produces the output:

``` console
> g++ -c foo.cpp
> dmd bar.d foo.o -L-lstdc++ && ./bar
obj2's a is 1
obj2's b is 3
value of a is 20
value of b is 40
value of c is 60
the buffer numbers of index 0 is 30
the buffer numbers of index 1 is 60
the buffer numbers of index 2 is 90
```

## Runtime Type Identification

D runtime type identification uses completely different techniques than
C++. The two are incompatible.

## Exception Handling

Exception interoperability is a work in progress.

At present, C++ exceptions cannot be caught in or thrown from D, and D
exceptions cannot be caught in or thrown from C++. Additionally, objects
in C++ stack frames are not guaranteed to be destroyed when unwinding
the stack due to a D exception, and vice versa.

The plan is to support all of the above except throwing D exceptions
directly in C++ code (but they will be throwable indirectly by calling
into a D function with C++ linkage).

## Comparing D Immutable and Const with C++ Const

Const, Immutable Comparison

**Feature**

**D**

**C++98**

`const`
keyword

Yes

Yes

`immutable`
keyword

Yes

No

const notation

``` d_code
// Functional:
//ptr to const ptr to const int
const(int*)* p;
```

``` cppcode
// Postfix:
//ptr to const ptr to const int
const int *const *p;
```

transitive const

``` d_code
// Yes:
//const ptr to const ptr to const int
const int** p;
**p = 3; // error
```

``` cppcode
// No:
// const ptr to ptr to int
int** const p;
**p = 3;    // ok
```

cast away const

``` d_code
// Yes:
// ptr to const int
const(int)* p;
int* q = cast(int*)p; // ok
```

``` cppcode
// Yes:
// ptr to const int
const int* p;
int* q = const_cast<int*>p; //ok
```

cast+mutate

``` d_code
// No:
// ptr to const int
const(int)* p;
int* q = cast(int*)p;
*q = 3;   // undefined behavior
```

``` cppcode
// Yes:
// ptr to const int
const int* p;
int* q = const_cast<int*>p;
*q = 3;   // ok
```

overloading

``` d_code
// Yes:
void foo(int x);
void foo(const int x);  //ok
```

``` cppcode
// No:
void foo(int x);
void foo(const int x);  //error
```

const/mutable aliasing

``` d_code
// Yes:
void foo(const int* x, int* y)
{
    bar(*x); // bar(3)
    *y = 4;
    bar(*x); // bar(4)
}
...
int i = 3;
foo(&i, &i);
```

``` cppcode
// Yes:
void foo(const int* x, int* y)
{
    bar(*x); // bar(3)
    *y = 4;
    bar(*x); // bar(4)
}
...
int i = 3;
foo(&i, &i);
```

immutable/mutable aliasing

``` d_code
// No:
void foo(immutable int* x, int* y)
{
    bar(*x); // bar(3)
    *y = 4;  // undefined behavior
    bar(*x); // bar(??)
}
...
int i = 3;
foo(cast(immutable)&i, &i);
```

No immutables

type of string literal

`immutable(char)[]`

`const char*`

string literal to non-const

not allowed

allowed, but deprecated
