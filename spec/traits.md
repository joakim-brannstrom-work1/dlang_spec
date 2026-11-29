# Traits

Traits are extensions to the language to enable programs, at compile time, to get at information internal to the compiler. This is also known as compile-time reflection. It is done as a special, easily extended syntax (similar to Pragmas) so that new capabilities can be added as required.

```bnf
TraitsExpression:
    __traits ( TraitsKeyword , TraitsArguments )

TraitsArguments:
    TraitsArgument
    TraitsArgument , TraitsArguments

TraitsArgument:
    AssignExpression
    Type
```

## Type Classification Traits

These traits check if a type or expression matches a specific category. They return `true` if all arguments match, otherwise `false`. If no arguments are provided, they return `false`.

- **`isArithmetic`**: Returns true for arithmetic types (integral and floating point).
- **`isIntegral`**: Returns true for integral types (`byte`, `int`, `long`, `bool`, `char`, enums with integral base, etc.).
- **`isFloating`**: Returns true for floating point types (`float`, `double`, `real`, complex types, enums with floating base, etc.).
- **`isScalar`**: Returns true for scalar types (integral, floating point, pointers, vectors of scalars, enums with scalar base).
- **`isUnsigned`**: Returns true for unsigned types (`ubyte`, `uint`, `bool`, `char`, enums with unsigned base, etc.).
- **`isStaticArray`**: Returns true for static array types.
- **`isAssociativeArray`**: Returns true for associative array types.
- **`isAbstractClass`**: Returns true for abstract classes.
- **`isFinalClass`**: Returns true for final classes.
- **`isPOD`**: Returns true if the type is a Plain Old Data (POD) type.
- **`isZeroInit`**: Returns true if the type's default initializer is all zero bits. Note that classes always return true because their default initializer is `null`.

```d
enum E : int { a, b }

static assert(__traits(isArithmetic, int, 3.14));
static assert(__traits(isIntegral, bool, char, E));
static assert(!__traits(isIntegral, float, void*));
static assert(__traits(isScalar, int, float, void*, E));
static assert(__traits(isUnsigned, uint, bool));
static assert(__traits(isStaticArray, int[3]));
static assert(!__traits(isStaticArray, int[]));

struct S1 { int x; }
struct S2 { int x = -1; }
static assert(__traits(isZeroInit, S1));
static assert(!__traits(isZeroInit, S2));
```

## Structural & Constructor Traits

These traits inspect the structural properties and special constructors of a type.

- **`isCopyable`**: Returns true if the type can be copied (i.e., it doesn't have a disabled copy constructor).
- **`hasCopyConstructor`**: Returns true if the struct has a copy constructor (`this(ref T)`).
- **`hasMoveConstructor`**: Returns true if the struct has a move constructor (`this(T)`).
- **`hasPostblit`**: Returns true if the struct has a postblit (`this(this)`).

```d
struct Copyable { }
struct NoCopy { @disable this(this); }
struct WithCopyCtor { this(ref S s) {} }
struct WithMoveCtor { this(S s) {} }
struct WithPostblit { this(this) {} }

static assert(__traits(isCopyable, Copyable));
static assert(!__traits(isCopyable, NoCopy));

static assert(__traits(hasCopyConstructor, WithCopyCtor));
static assert(__traits(hasMoveConstructor, WithMoveCtor));
static assert(__traits(hasPostblit, WithPostblit));
```

## Member & Alias Traits

- **`getAliasThis`**: Returns a sequence of names (as strings) of members used in `alias this` declarations. Returns an empty sequence if none exist.
- **`hasMember`**: Returns true if the type has a member with the given name.
- **`getMember`**: Returns the member of the type with the given name.
- **`allMembers`**: Returns a sequence of all members of the type.
- **`derivedMembers`**: Returns a sequence of members derived from base classes/templates.

```d
struct S {
    string var;
    alias var this;
}

static assert(__traits(getAliasThis, S) == ["var"]);
static assert(__traits(hasMember, S, "var"));
static assert(!__traits(hasMember, S, "missing"));

alias members = __traits(allMembers, S);
```

## Virtual Function Traits

- **`getVirtualFunctions`**: Returns a sequence of symbols for all virtual functions (including final functions that don't override anything).
- **`getVirtualMethods`**: Same as `getVirtualFunctions`, but excludes final functions that do not override anything. Takes a class type and a function name string.
- **`getVirtualIndex`**: Returns the virtual function index for a given function symbol.

```d
class C {
    void foo() {}
    int foo(int i) { return i; }
}

void main() {
    foreach (func; __traits(getVirtualMethods, C, "foo")) {
        // func is a virtual method overload
    }
}
```

## Identifier & Name Traits

- **`identifier`**: Returns the identifier (name) of a symbol as a string.
- **`fullyQualifiedName`**: Returns the fully qualified name of a symbol.
- **`getCppNamespaces`**: Returns the C++ namespaces for a symbol (used in C++ interop).
- **`getLinkage`**: Returns the linkage of a symbol (e.g., `"D"`, `"C"`, `"C++"`).
- **`getLocation`**: Returns a string with the file and line number where a symbol is defined.

```d
void myFunction() {}

static assert(__traits(identifier, myFunction) == "myFunction");
static assert(__traits(getLinkage, myFunction) == "D");
```

## Compilation & Execution Traits

- **`compiles`**: Returns true if the given expression compiles, false otherwise. Useful for SFINAE-like patterns.
- **`toType`**: Takes a mangled type name string and returns the corresponding type. Inverse of `.mangleof`.
- **`initSymbol`**: Returns the initializer symbol for a type.
- **`parameters`**: Returns a sequence of parameter types for a function.

```d
// compiles example
static assert(__traits(compiles, 1 + 2));
static assert(!__traits(compiles, 1 + "a"));

// toType example
Type!(__traits(toType, "i")) j = 3; // declares j as int
static assert(is(Type!(__traits(toType, (int*).mangleof)) == int*));

// parameters example
void func(int, string) {}
alias params = __traits(parameters, func);
static assert(is(params[0] == int));
static assert(is(params[1] == string));
```

## Other Traits

- **`isSame`**: Returns true if all arguments are the same type.
- **`isNested`**: Returns true if the function/symbol is nested.
- **`isDisabled`**: Returns true if the function/symbol is disabled.
- **`isTemplate`**: Returns true if the symbol is a template.
- **`isRef` / `isOut` / `isLazy`**: Check parameter storage classes or function attributes.
- **`isOverrideFunction` / `isFinalFunction` / `isStaticFunction` / `isAbstractFunction`**: Check function attributes.
- **`isDeprecated` / `isFuture`**: Check deprecation or future language features.
- **`isModule` / `isPackage` / `isCOMClass`**: Check if a symbol is a module, package, or COM class.
- **`parent` / `child`**: Navigate scope hierarchy.
- **`getAttributes`**: Returns a sequence of type attributes (e.g., `const`, `shared`, pointers).
- **`getFunctionAttributes`**: Returns function attributes.
- **`getFunctionVariadicStyle`**: Returns the variadic style of a function.
- **`getOverloads`**: Returns all overloads of a function.
- **`getParameterStorageClasses`**: Returns storage classes of function parameters.
- **`getUnitTests`**: Returns unit tests for a symbol.
- **`getBitfieldOffset` / `getBitfieldWidth`**: Get bitfield properties.
- **`getVisibility` / `getProtection`**: Get visibility/protection levels.
- **`getTargetInfo`**: Get target-specific information.
- **`classInstanceSize` / `classInstanceAlignment`**: Get size and alignment of a class instance including virtual function table.

```d
// isSame example
static assert(__traits(isSame, int, int));
static assert(!__traits(isSame, int, long));

// getAttributes example
static assert(__traits(getAttributes, const(int)*) == [const, pointer]);
```

Traits provide a powerful mechanism for compile-time introspection and generic programming in D, enabling templates and metaprogramming to adapt based on type properties and compiler information.
