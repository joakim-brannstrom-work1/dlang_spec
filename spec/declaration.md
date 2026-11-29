# Declarations

D supports several kinds of declarations:

- **Function declarations** (`FuncDeclaration`)
- **Variable declarations** (`VarDeclarations`)
- **Alias declarations** (`AliasDeclaration`, `AliasAssign`)
- **Aggregate declarations** (classes, interfaces, structs, unions)
- **Enum declarations** (`EnumDeclaration`)
- **Import declarations** (`ImportDeclaration`)
- **Template declarations** (`TemplateDeclaration`, `TemplateMixin`)
- **Static assertions** (`StaticAssert`)
- **Conditional declarations** (`ConditionalDeclaration`)
- **Static foreach declarations** (`StaticForeachDeclaration`)

## Variable Declarations

```d
int x;
int* p;
int[] arr;
int[3] staticArr;
```

### Declaration Syntax

D uses right-to-left reading for declarations (like C's "declaration mirrors use" principle):

```d
int x;           // x is an int
int* x;          // x is a pointer to int
int** x;         // x is a pointer to a pointer to int
int[] x;         // x is a dynamic array of ints
int*[] x;        // x is an array of pointers to int
int[]* x;        // x is a pointer to an array of ints
int[3] x;        // x is a static array of 3 ints
int[3][5] x;     // x is a static array of 5 arrays of 3 ints
```

### Multiple Declarations

All symbols in a multi-declaration must have the same type (unlike C):

```d
int x, y;       // both are ints
int* x, y;      // both are pointers to int (unlike C where y would be int)
int[] x, y;     // both are arrays of ints
```

### Function Pointers

Use the `function` keyword:

```d
int function(char) fp;       // pointer to function taking char, returning int
int function(char)[] fpa;    // array of such function pointers
```

The `function` keyword makes the syntax unambiguous without needing forward type declarations.

## Storage Classes

Available storage classes include:

- **Linkage**: `extern`, `extern(C)`, `extern(C++)`, `extern(Windows)`, etc.
- **Visibility**: `public`, `private`, `protected`, `package`, `export`
- **Immutability**: `const`, `immutable`, `inout`, `shared`
- **Lifetime**: `static`, `enum`, `scope`, `__gshared`
- **Functions**: `abstract`, `final`, `override`, `synchronized`, `nothrow`, `pure`, `ref`
- **Other**: `deprecated`, `align(n)`, `@attribute`

## Initialization

Variables without an initializer get the default `.init` value for their type.

### Struct and Array Initializers

```d
struct S { int i; }

S s = {};           // struct initializer
S[] a = [{2}];      // array of struct initializers
```

### Void Initializer

Use `void` to explicitly skip initialization:

```d
int x = void;  // x is uninitialized
```

Not allowed in `@safe` code for types containing pointers.

## Auto Declarations

The `auto` keyword infers the type from the initializer:

```d
auto x = 5;        // int
auto y = 3.14;     // double
auto z = "hello";  // immutable(char)[5]
```

## Type Aliases

### `alias`

Creates a new name for an existing type:

```d
alias MyInt = int;
MyInt x = 5;
```

### `typedef` (deprecated)

Older C-style aliasing, replaced by `alias`.

## Enum Declarations

```d
enum Color { red, green, blue }
enum Status : int { ok = 0, error = 1 }
```

Enums can have an explicit underlying type and values.

## Scope Variables

The `scope` attribute ensures a resource is released when it goes out of scope:

```d
void func()
{
    scope file = new File("test.txt");
    // file is destroyed when func() returns
}
```

## Ref Storage Class

### `ref` Parameters

`ref` makes a parameter a reference to the caller's variable:

```d
void swap(ref int a, ref int b)
{
    int temp = a;
    a = b;
    b = temp;
}
```

### `ref` Return Values

Functions can return references:

```d
ref int getElem(int[] arr, size_t i)
{
    return arr[i];
}
```

### `ref` Variables

Local `ref` variables bind to another variable:

```d
int x = 5;
ref int r = x;
r = 10;  // x is now 10
```

## Static Variables

`static` variables have program-lifetime storage:

```d
void func()
{
    static int counter = 0;  // persists across calls
    counter++;
}
```

## Enum Variables

`enum` variables are compile-time constants:

```d
enum int MAX_SIZE = 100;
```

## Shared Variables

`shared` marks variables for multi-thread access:

```d
shared int globalCounter;
```

## Const/Immutable Variables

```d
const int x = 5;      // read-only view
immutable int y = 10; // truly constant
```

See [Type Qualifiers](const3.md) for details.

## Key Differences from C

1. All declarations in a multi-declarator must have the same type
2. Function pointers use `function` keyword, not `*`
3. Array dimensions come after the type, not the identifier
4. No need for clockwise/spiral rule parsing
5. `auto` type inference is built in
