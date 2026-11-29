# Modules

```bnf
Module:
    ModuleDeclaration
    ModuleDeclaration DeclDefs
    DeclDefs

DeclDef:
    AttributeSpecifier
    Declaration
    Constructor
    Destructor
    Postblit
    Invariant
    UnitTest
    AliasThis
    StaticConstructor
    StaticDestructor
    SharedStaticConstructor
    SharedStaticDestructor
    ConditionalDeclaration
    DebugSpecification
    VersionSpecification
    MixinDeclaration
    EmptyDeclaration

EmptyDeclaration:
    ;
```

Modules have a one-to-one correspondence with source files. When not explicitly set via a *ModuleDeclaration*, a module's name defaults to the name of the file stripped of its path and extension.

A module's name automatically acts as a namespace scope for its contents. Modules superficially resemble classes, but differ in that:
- Only one instance of a module exists, and it is statically allocated
- Modules do not have virtual tables
- Modules do not inherit, do not have super modules
- A source file may contain only one module
- Symbols in a module can be imported
- Modules are always compiled at global scope and are unaffected by surrounding attributes or other modifiers

Modules can be grouped into hierarchies called *packages*.

Modules offer several guarantees:
- The order in which modules are imported does not affect their semantics
- The semantics of a module are not affected by the scope in which it is imported
- If a module C imports modules A and B, any modifications to B will not silently change code in C that is dependent on A

## Module Declaration

The *ModuleDeclaration* sets the name of the module and what package it belongs to. If absent, the module name is taken to be the same name (stripped of path and extension) of the source file name.

```bnf
ModuleDeclaration:
    ModuleAttributesopt module ModuleFullyQualifiedName ;

ModuleFullyQualifiedName:
    ModuleName
    Packages . ModuleName

ModuleName:
    Identifier

Packages:
    PackageName
    Packages . PackageName

PackageName:
    Identifier
```

The *Identifier*s preceding the rightmost *Identifier* are the *Packages* that the module is in. The packages correspond to directory names in the source file path. Package and module names cannot be *Keyword*s.

If present, the *ModuleDeclaration* must be the first and only such declaration in the source file, and may be preceded only by comments and `#line` directives.

```d
module c.stdio; // module stdio in the c package
```

By convention, package and module names are all lower case. This is because these names have a one-to-one correspondence with the operating system's directory and file names, and many file systems are not case sensitive.

If the file name of a module is an invalid module name (e.g. `foo-bar.d`), use a module declaration to set a valid module name:

```d
module foo_bar;
```

**Best Practices:**
- *PackageName*s and *ModuleName*s should be composed of ASCII characters: lower case letters, digits or `_` to ensure maximum portability
- File names for packages and modules should be composed only of ASCII lower case letters, digits, and `_`s, and should not be a *Keyword*

## Deprecated Modules

A *ModuleDeclaration* can have an optional *DeprecatedAttribute*. The compiler will produce a message when the deprecated module is imported:

```d
deprecated module foo;
```

```d
module bar;
import foo;  // Deprecated: module foo is deprecated
```

A *DeprecatedAttribute* can have an optional *AssignExpression* argument to provide a more informative message:

```d
deprecated("Please use foo2 instead.")
module foo;
```

```d
module bar;
import foo;  // Deprecated: module foo is deprecated - Please use foo2 instead.
```

## Import Declarations

Symbols from one module are made available in another module by using the *ImportDeclaration*:

```bnf
ImportDeclaration:
    import ImportList ;
    static import ImportList ;

ImportList:
    Import
    ImportBindings
    Import , ImportList

Import:
    ModuleFullyQualifiedName
    ModuleAliasIdentifier = ModuleFullyQualifiedName

ImportBindings:
    Import : ImportBindList

ImportBindList:
    ImportBind
    ImportBind , ImportBindList

ImportBind:
    Identifier
    Identifier = Identifier

ModuleAliasIdentifier:
    Identifier
```

*ModuleFullyQualifiedName*s in the *ImportDeclaration* must be fully qualified with whatever packages they are in. They are not considered to be relative to the module that imports them.

### Simple Import

```d
module myapp.main;

import std.stdio; // import module stdio from package std

class Foo : BaseClass
{
    import myapp.foo;  // import module myapp.foo in this class' scope
    void bar ()
    {
        import myapp.bar;  // import module myapp.bar in this function' scope
        writeln("hello!");  // calls std.stdio.writeln
    }
}
```

### Symbol Lookup

When a symbol name is used unqualified, a two-phase lookup is used:

1. **First phase**: The module scope is searched, starting from the innermost scope
2. **Second phase**: If not found, imports are searched (inherited scopes are ignored)

Symbol lookup stops as soon as a matching symbol is found. If two symbols with the same name are found at the same lookup phase, this ambiguity results in a compilation error.

```d
module A;
void foo();
void bar();
```

```d
module B;
void foo();
void bar();
```

```d
module C;
import A;
void foo();
void test()
{
    foo(); // C.foo() is called, it is found before imports are searched
    bar(); // A.bar() is called, since imports are searched
}
```

```d
module D;
import A;
import B;
void test()
{
    foo();   // error, A.foo() or B.foo() ?
    A.foo(); // ok, call A.foo()
    B.foo(); // ok, call B.foo()
}
```

```d
module E;
import A;
import B;
alias foo = B.foo;
void test()
{
    foo();   // call B.foo()
    A.foo(); // call A.foo()
    B.foo(); // call B.foo()
}
```

### Public Imports

By default, imports are *private*. This means that if module A imports module B, and module B imports module C, then names inside C are visible only inside B and not inside A.

An import can be explicitly declared *public*, which will cause names from the imported module to be visible to further imports:

```d
module W;
void foo() { }
```

```d
module X;
void bar() { }
```

```d
module Y;
import W;
public import X;
...
foo();  // calls W.foo()
bar();  // calls X.bar()
```

```d
module Z;
import Y;
...
foo();   // error, foo() is undefined
bar();   // ok, calls X.bar()
X.bar(); // ditto
Y.bar(); // ok, Y.bar() is an alias to X.bar()
```

### Static Imports

A static import requires the use of a fully qualified name to reference the module's names:

```d
static import std.stdio;

void main()
{
    writeln("hello!");           // error, writeln is undefined
    std.stdio.writeln("hello!"); // ok, writeln is fully qualified
}
```

### Renamed Imports

A local name for an import can be given, through which all references to the module's symbols must be qualified:

```d
import io = std.stdio;

void main()
{
    io.writeln("hello!");        // ok, calls std.stdio.writeln
    std.stdio.writeln("hello!"); // error, std is undefined
    writeln("hello!");           // error, writeln is undefined
}
```

**Best Practices:** Renamed imports are handy when dealing with very long import names.

### Selective Imports

Specific symbols can be exclusively imported from a module and bound into the current namespace:

```d
import std.stdio : writeln, foo = write;

void main()
{
    std.stdio.writeln("hello!"); // error, std is undefined
    writeln("hello!");           // ok, writeln bound into current namespace
    write("world");              // error, write is undefined
    foo("world");                // ok, calls std.stdio.write()
    fwritefln(stdout, "abc");    // error, fwritefln undefined
}
```

`static` cannot be used with selective imports.

### Combined Renaming and Selective Imports

```d
import io = std.stdio : foo = writeln;

void main()
{
    writeln("bar");           // error, writeln is undefined
    std.stdio.foo("bar");     // error, foo is bound into current namespace
    std.stdio.writeln("bar"); // error, std is undefined
    foo("bar");               // ok, foo is bound into current namespace
    io.writeln("bar");        // ok, io=std.stdio bound the name io
    io.foo("bar");            // error, foo is bound into current namespace
}
```

### Import Scope

Import declarations may be used at any scope:

```d
void main()
{
    import std.stdio;
    writeln("bar");
}
```

In function scopes, imported symbols only become visible after the import declaration lexically appears in the function body. Imported symbols at function scope cannot be forward referenced:

```d
void main()
{
    void writeln(string) {}
    void foo()
    {
        writeln("bar"); // calls main.writeln
        import std.stdio;
        writeln("bar"); // calls std.stdio.writeln
        void writeln(string) {}
        writeln("bar"); // calls main.foo.writeln
    }
    writeln("bar"); // calls main.writeln
    std.stdio.writeln("bar");  // error, std is undefined
}
```

### Module Scope Lookup

A leading dot (`.`) causes the identifier to be looked up in the module scope:

```d
const int x = 1;

void main()
{
    int x = 5;
    assert(x == 5); // main.x, not global x
    assert(.x == 1); // global x
}
```
