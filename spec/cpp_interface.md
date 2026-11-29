# Interfacing to C++

D can interface directly with C++ by matching C++ name mangling, calling conventions, and vtable layout for single inheritance.

## Platform Support

- **Windows**: Prefer linking to MSVC compiled binaries
- **Linux**: Linking to both GCC and Clang compiled binaries is supported
- **MacOS**: Prefer linking to Clang compiled binaries

## Calling C++ Functions from D

Declare C++ functions with `extern(C++)` linkage:

```d
extern (C++) int foo(int i, int j, int k);

void main()
{
    foo(1, 2, 3);
}
```

Compile C++ with a C++ compiler, D with a D compiler, then link together:
```
g++ -c foo.cpp
dmd bar.d foo.o -L-lstdc++
```

**Key points:**
- D understands C++ name mangling and calling conventions
- Functions with C++ linkage in the global namespace must be globally unique
- No nonstandard C++ extensions (`__cdecl`, `__stdcall`, etc.) in D
- No `volatile` type modifier in D
- Strings are not null-terminated in D

## C++ Namespaces

C++ namespaces map to D modules. Use `extern(C++)` with the module system:

```d
// C++: namespace MyNamespace { void func(); }
extern (C++)
{
    module MyNamespace;
    void func();
}
```

## Data Type Compatibility

D and C++ share basic types (`int`, `char`, `float`, `double`, pointers). Key differences:

- D strings are UTF-8 encoded, not null-terminated
- D arrays are slices (pointer + length), not raw pointers
- D `bool` is distinct from `int`, while C++ treats `bool` as integral

## C++ Classes

D can call C++ classes with single inheritance. Multiple inheritance and virtual inheritance have limitations.

### Class Declaration

```d
extern (C++)
{
    class MyClass
    {
        this(int x);
        void method();
        int value;
    }
}
```

### Instantiation

```d
auto obj = new MyClass(5);
obj.method();
```

### Virtual Functions

D matches C++ vtable layout for single inheritance. Virtual functions are called through the vtable.

### Destructors

C++ destructors are called when D objects are garbage collected or explicitly destroyed with `destroy()`.

### Static Members

C++ static class members can be accessed from D:

```d
extern (C++)
{
    class MyClass
    {
        static int count;
    }
}

void main()
{
    writeln(MyClass.count);
}
```

## C++ Templates

C++ template instantiations are treated as concrete types. Declare specific instantiations:

```d
extern (C++)
{
    // C++: template<typename T> class Vector;
    // For Vector<int>:
    class Vector_int
    {
        void push_back(int);
        int operator[](size_t);
    }
}
```

## C++ Exceptions

D can catch C++ exceptions using `try`/`catch`:

```d
extern (C++)
{
    void mayThrow();
}

void main()
{
    try
    {
        mayThrow();
    }
    catch (Exception e)
    {
        // Handle C++ exception
    }
}
```

**Note**: Exception handling interoperability may be platform-specific.

## C++ Standard Library

Link with `-L-lstdc++` on GCC/Clang platforms. MSVC links standard library automatically.

## Limitations

- Multiple inheritance: Limited support
- Virtual inheritance: Not supported
- RTTI: Limited interoperability
- Templates: Must declare specific instantiations
- Exceptions: Platform-dependent
- Overloading: Use explicit function names

## Best Practices

1. Prefer `extern(C)` for simple functions when C++ features aren't needed
2. Use D structs/classes for new code, interface to C++ only when necessary
3. Be aware of memory management differences (GC vs manual)
4. Test on target platform due to ABI variations
