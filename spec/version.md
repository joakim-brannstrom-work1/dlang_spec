# Conditional Compilation

*Conditional compilation* is the process of selecting which code to compile and which code to not compile.

## Syntax

```bnf
ConditionalDeclaration:
    Condition DeclarationBlock
    Condition DeclarationBlock else DeclarationBlock
    Condition : DeclDefsopt
    Condition DeclarationBlock else : DeclDefsopt

ConditionalStatement:
    Condition NoScopeNonEmptyStatement
    Condition NoScopeNonEmptyStatement else NoScopeNonEmptyStatement
```

If the *Condition* is satisfied, the following *DeclarationBlock* or *Statement* is compiled in. If not satisfied, the *DeclarationBlock* or *Statement* after the optional `else` is compiled in.

Any *DeclarationBlock* or *Statement* that is not compiled in still must be syntactically correct.

No new scope is introduced, even if the *DeclarationBlock* or *Statement* is enclosed by `{ }`.

*ConditionalDeclaration*s and *ConditionalStatement*s can be nested.

The *StaticAssert* can be used to issue errors at compilation time for branches of the conditional compilation that are errors.

## Condition Forms

```bnf
Condition:
    VersionCondition
    DebugCondition
    StaticIfCondition
```

## Version Condition

```bnf
VersionCondition:
    version ( Identifier )
    version ( unittest )
    version ( assert )
```

Versions enable multiple versions of a module to be implemented with a single source file.

The *VersionCondition* is satisfied if *Identifier* matches a *version identifier*.

Version identifiers can be set:
- On the command line with the `-version` switch
- In the module with a *VersionSpecification*
- Predefined by the compiler

Version identifiers are in their own unique namespace; they do not conflict with debug identifiers or other symbols. Version identifiers defined in one module have no influence over other imported modules.

### Example

```d
int k;
version (Demo) // compile in this code block for the demo version
{
    int i;
    int k;    // error, k already defined

    i = 3;
}
x = i;      // uses the i declared above
```

```d
version (X86)
{
    ... // implement custom inline assembler version
}
else
{
    ... // use default, but slow, version
}
```

### Special Version Conditions

- `version(unittest)` is satisfied if and only if the code is compiled with unit tests enabled (the `-unittest` option on *dmd*).

### Version Specification

```bnf
VersionSpecification:
    version = Identifier ;
```

Version specifications group features under one major version:

```d
version (ProfessionalEdition)
{
    version = FeatureA;
    version = FeatureB;
    version = FeatureC;
}
version (HomeEdition)
{
    version = FeatureA;
}
...
version (FeatureB)
{
    ... implement Feature B ...
}
```

Version identifiers or levels may not be forward referenced:

```d
version (Foo)
{
    int x;
}
version = Foo;  // error, Foo already used
```

*VersionSpecification*s may only appear at module scope.

### Purpose of Version vs Debug

- **Debug statements**: For adding debug code that is removed for the release version.
- **Version statements**: To aid in portability and multiple release versions.

### Example: Full vs Demo Version

```d
class Foo
{
    int a, b;

    version(full)
    {
        int extrafunctionality()
        {
            ...
            return 1;  // extra functionality is supported
        }
    }
    else // demo
    {
        int extrafunctionality()
        {
            return 0;  // extra functionality is not supported
        }
    }
}
```

## Predefined Version Identifiers

Several environmental version identifiers are predefined for consistent usage. Version identifiers do not conflict with other identifiers; they are in a separate namespace. Predefined version identifiers are global, applying to all modules being compiled and imported.

### Compiler Identifiers

| Identifier | Description |
|------------|-------------|
| `DigitalMars` | DMD (Digital Mars D) is the compiler |
| `GNU` | GDC (GNU D Compiler) is the compiler |
| `LDC` | LDC (LLVM D Compiler) is the compiler |
| `SDC` | SDC (Snazzy D Compiler) is the compiler |

### Operating System Identifiers

| Identifier | Description |
|------------|-------------|
| `Windows` | Microsoft Windows systems |
| `Win32` | Microsoft 32-bit Windows systems |
| `Win64` | Microsoft 64-bit Windows systems |
| `linux` | All Linux systems |
| `OSX` | macOS |
| `iOS` | iOS |
| `FreeBSD` | FreeBSD |
| `OpenBSD` | OpenBSD |
| `NetBSD` | NetBSD |
| `BSD` | All other BSDs |
| `Solaris` | Solaris |
| `Posix` | All POSIX systems (includes Linux, FreeBSD, macOS, Solaris, etc.) |
| `Android` | The Android platform |
| `Emscripten` | The Emscripten platform |
| `Haiku` | The Haiku operating system |
| `AIX` | IBM Advanced Interactive eXecutive OS |
| `Cygwin` | The Cygwin environment |
| `MinGW` | The MinGW environment |
| `FreeStanding` | An environment without an operating system (such as Bare-metal targets) |

### C Runtime Identifiers

| Identifier | Description |
|------------|-------------|
| `CRuntime_Bionic` | Bionic C runtime |
| `CRuntime_DigitalMars` | DigitalMars C runtime |
| `CRuntime_Glibc` | Glibc C runtime |
| `CRuntime_Microsoft` | Microsoft C runtime |
| `CRuntime_Musl` | musl C runtime |
| `CRuntime_Newlib` | newlib C runtime |

### C++ Runtime Identifiers

| Identifier | Description |
|------------|-------------|
| `CppRuntime_DigitalMars` | DigitalMars C++ runtime |
| `CppRuntime_LLVM` | LLVM libc++ C++ runtime |
| `CppRuntime_GNU` | GNU libstdc++ C++ runtime |
| `CppRuntime_Microsoft` | Microsoft C++ runtime |

### Architecture Identifiers

| Identifier | Description |
|------------|-------------|
| `X86` | Intel and AMD 32-bit processors |
| `X86_64` | Intel and AMD 64-bit processors |
| `ARM` | The ARM architecture (32-bit) |
| `ARM_Thumb` | ARM in any Thumb mode |
| `AArch64` | Advanced RISC Machine architecture (64-bit) |
| `WebAssembly` | WebAssembly virtual ISA, 32-bit |
| `PPC` | PowerPC architecture, 32-bit |
| `PPC64` | PowerPC architecture, 64-bit |
| `MIPS32` | MIPS architecture, 32-bit |
| `MIPS64` | MIPS architecture, 64-bit |
| `RISCV32` | RISC-V architecture, 32-bit |
| `RISCV64` | RISC-V architecture, 64-bit |
| `SPARC` | SPARC architecture, 32-bit |
| `SPARC64` | SPARC architecture, 64-bit |
| `SystemZ` | System Z architecture, 64-bit |
| `AVR` | 8-bit Atmel AVR Microcontrollers |
| `NVPTX` | Nvidia PTX architecture, 32-bit |
| `NVPTX64` | Nvidia PTX architecture, 64-bit |

### Endianness

| Identifier | Description |
|------------|-------------|
| `LittleEndian` | Byte order, least significant first |
| `BigEndian` | Byte order, most significant first |

### D Language Feature Identifiers

| Identifier | Description |
|------------|-------------|
| `D_BetterC` | [D as Better C](../spec/betterc.html) code (`-betterC` switch) |
| `D_Exceptions` | Exception handling is supported (false with `-betterC`) |
| `D_ModuleInfo` | ModuleInfo is supported (false with `-betterC`) |
| `D_TypeInfo` | Runtime type information is supported (false with `-betterC`) |
| `D_Version2` | This is a D version 2 compiler |
| `D_Coverage` | Code coverage analysis instrumentation (`-cov` switch) |
| `D_Ddoc` | Ddoc documentation generation (`-D` switch) |
| `D_LP64` | Pointers are 64 bits (`-m64` switch) |
| `D_PIC` | Position Independent Code (`-fPIC` switch) |
| `D_PIE` | Position Independent Executable (`-fPIE` switch) |
| `D_SIMD` | Vector extensions (via `__simd`) are supported |
| `D_AVX` | AVX Vector instructions are supported |
| `D_AVX2` | AVX2 Vector instructions are supported |
| `D_NoBoundsChecks` | Array bounds checks are disabled (`-boundscheck=off`) |
| `D_Optimized` | Compiling with enabled optimizations (`-O`) |
| `D_HardFloat` | Target hardware has a floating-point unit |
| `D_SoftFloat` | Target hardware does not have a floating-point unit |

### Contract & Unit Test Identifiers

| Identifier | Description |
|------------|-------------|
| `unittest` | Unit tests are enabled (`-unittest` switch) |
| `assert` | Checks are being emitted for AssertExpressions |
| `D_PreConditions` | Checks for in contracts |
| `D_PostConditions` | Checks for out contracts |
| `D_Invariants` | Checks for class and struct invariants |

### Special Identifiers

| Identifier | Description |
|------------|-------------|
| `none` | Never defined; used to disable a section of code |
| `all` | Always defined; opposite of `none` |

### Deprecated Identifiers

| Identifier | Replacement |
|------------|-------------|
| `darwin` | Use `OSX` instead |
| `Thumb` | Use `ARM_Thumb` instead |
| `S390X` | Use `SystemZ` instead |

### Reserved Identifiers

The version identifier namespace beginning with "D_" is reserved for identifiers indicating D language specification or new feature conformance. Identifiers derived from the listed ones by appending any character(s) are also reserved (e.g., `ARM_foo` and `Windows_bar` are reserved, while `foo_ARM` and `bar_Windows` are not).

Predefined version identifiers from this list cannot be set from the command line or from version statements.

Compiler vendor specific versions can be predefined if the trademarked vendor identifier prefixes it:

```d
version(DigitalMars_funky_extension)
{
    ...
}
```

## Debug Condition

```bnf
DebugCondition:
    debug
    debug ( Identifier )
```

Two versions of programs are commonly built: a release build and a debug build. The debug build includes extra error checking code, test harnesses, pretty-printing code, etc. The debug statement conditionally compiles in its statement body. It is D's equivalent of C's `#ifdef DEBUG` / `#endif` pairs.

- The `debug` condition is satisfied when the `-debug` switch is passed to the compiler.
- The `debug(Identifier)` condition is satisfied when the debug identifier matches *Identifier*.

### Example

```d
class Foo
{
    int a, b;
debug:
    int flag;
}
```

### DebugStatements

A *ConditionalStatement* that has a *DebugCondition* is called a *DebugStatement*. *DebugStatements* have relaxed semantic checks: `pure`, `@nogc`, `nothrow`, and `@safe` checks are not performed. *DebugStatements* do not influence the inference of these attributes.

**Undefined Behavior:** Since these checks are bypassed, it is up to the programmer to ensure the code is correct. For example, throwing an exception in a `nothrow` function is undefined behavior.

**Best Practice:** This enables easy insertion of debugging code by bypassing otherwise stringent attribute checks. Never ship release code that has *DebugStatements* enabled.

### Debug Specification

```bnf
DebugSpecification:
    debug = Identifier ;
```

Debug identifiers are set either by:
- The command line switch `-debug`
- A *DebugSpecification*

Debug specifications only affect the module they appear in; they do not affect imported modules. Debug identifiers are in their own namespace, independent from version identifiers and other symbols.

It is illegal to forward reference a debug specification:

```d
debug(foo) writeln("Foo");
debug = foo;    // error, foo used before set
```

*DebugSpecification*s may only appear at module scope.

Various different debug builds can be built with a parameter to debug:

```d
debug(identifier) { } // add in debug code if debug keyword is identifier
```

These are set by the command line as `-debug=identifier`.

## Static If Condition

```bnf
StaticIfCondition:
    static if ( AssignExpression )
```

`static if` allows compile-time conditional compilation based on any compile-time expression. It is commonly used with template metaprogramming to conditionally include code based on template parameters.
