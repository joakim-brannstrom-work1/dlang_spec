# D Application Binary Interface (ABI) Reference

## Overview

A D implementation that conforms to the D ABI generates libraries and binaries that can interoperate with D binaries built by other implementations. D code conforms to the target system's C ABI, so C and D code are freely linkable.

Data layout endianness follows the target machine (e.g., x86 is little endian).

## Primitive Types

| Type   | Size/Description                                      |
|--------|-------------------------------------------------------|
| bool   | 8 bit byte, 0 = false, 1 = true                       |
| byte   | 8 bit signed                                          |
| ubyte  | 8 bit unsigned                                        |
| short  | 16 bit signed                                         |
| ushort | 16 bit unsigned                                       |
| int    | 32 bit signed                                         |
| uint   | 32 bit unsigned                                       |
| long   | 64 bit signed                                         |
| ulong  | 64 bit unsigned                                       |
| cent   | 128 bit signed                                        |
| ucent  | 128 bit unsigned                                      |
| float  | 32 bit IEEE 754                                       |
| double | 64 bit IEEE 754                                       |
| real   | Implementation defined (x86: 80 bit IEEE 754 extended) |
| char   | 8 bit unsigned                                        |
| wchar  | 16 bit unsigned                                       |
| dchar  | 32 bit unsigned                                       |

## Delegates

Delegates are **fat pointers** with two parts:

| Offset | Property | Contents          |
|--------|----------|-------------------|
| 0      | .ptr     | Context pointer   |
| ptrsize| .funcptr | Function pointer  |

The context pointer can be a class `this` reference, a struct `this` pointer, a pointer to a closure, or a pointer to an enclosing function's stack frame.

## Struct and Union Layout

Structs and unions conform to the target's C ABI struct layout, with these D-specific exceptions:

- An `extern(D)` struct or union with no fields has size 1, not 0.
- Unions are name-mangled as if they were structs.

## Class Object Layout

A class instance object consists of:

| Offset | Property | Contents |
|--------|----------|----------|
| 0 | `.__vptr` | Pointer to vtable |
| ptrsize | `.__monitor` | Monitor for synchronization |
| ptrsize... | (interface vptrs) | Vptrs for interfaces implemented, left-to-right, most-to-least derived |
| ... | (super fields) | Super class's non-static fields and interface vptrs, least to most derived |
| ... | (named fields) | Non-static fields of this class |

### Virtual Function Table (vtable)

| Offset | Contents |
|--------|----------|
| 0 | Pointer to TypeInfo instance |
| ptrsize... | Pointers to virtual member functions |

### Inheritance Model

- The leftmost side of the inheritance graph shares vptrs (single inheritance).
- Each fork in the inheritance graph (multiple inheritance) creates a new vptr stored in the class instance.
- Every virtual method override requires a new vtbl with updated method pointers.
- Adjustor thunks are used to set the correct `this` pointer for implementing methods.

### Class Definition Runtime Objects

A class definition generates:
- An instance of `Class` called `ClassXXXX`
- A type `StaticClassXXXX` for static members
- An instance `StaticXXXX` holding the static member values

## Interfaces

### D Interfaces
An interface is a pointer to a vtbl. The `vtbl[0]` entry is a pointer to the `object.Interface` class instance. Entries `vtbl[1..$]` are pointers to virtual functions in declaration order.

### COM Interfaces
Differ from regular D interfaces: no `object.Interface` entry at `vtbl[0]`. All entries `vtbl[0..$]` are virtual function pointers in declaration order. Matches Windows COM object layout.

### C++ Interfaces
Match the layout of a C++ class using single inheritance on the target machine.

## Dynamic Arrays

A dynamic array is a fat pointer:

| Offset | Property | Contents        |
|--------|----------|-----------------|
| 0      | .length  | Array dimension |
| size_t | .ptr     | Pointer to data |

Declared as `type[] array;`. Static arrays (`type[dimension] array;`) are implemented like C arrays with the dimension part of the type. Static and dynamic arrays convert easily to each other.

## Associative Arrays

Associative arrays consist of a pointer to an opaque, implementation-defined type (hash map).

## Reference Types

D has implicit reference types. Classes are always referred to by reference — class instances can never reside on the stack or be passed as function parameters.

## Name Mangling

D uses name mangling for type-safe linking, encoding scope and type information into symbol names.

### Basic Format

```
MangledName: _D QualifiedName Type
             _D QualifiedName Z        // Internal symbols
```

### Key Mangling Rules

- **`M`** prefix: Function requiring a `this` pointer (class/struct methods)
- **Template instances**: Types and values of parameters are encoded (`__T` prefix, `__U` for constraint symbols)
- **Template arguments prefixed with `H`**: Match a specialized template parameter
- **Back references**: Previously emitted names/types are referenced by position (`Q` prefix) to avoid repetition

### Type Encoding (single/two character codes)

| Code | Type      | Code | Type       |
|------|-----------|------|------------|
| v    | void      | g    | byte       |
| h    | ubyte     | s    | short      |
| t    | ushort    | i    | int        |
| k    | uint      | l    | long       |
| m    | ulong     | zi   | cent       |
| zk   | ucent     | f    | float      |
| d    | double    | e    | real       |
| o    | ifloat    | p    | idouble    |
| j    | ireal     | q    | cfloat     |
| r    | cdouble   | c    | creal      |
| b    | bool      | a    | char       |
| u    | wchar     | w    | dchar      |
| Nn   | noreturn  | n    | null       |

### Compound Type Encoding

| Prefix | Meaning              |
|--------|----------------------|
| `A`    | Dynamic array        |
| `G`    | Static array         |
| `H`    | Associative array    |
| `P`    | Pointer              |
| `Nh`   | Vector               |
| `D`    | Delegate             |
| `C`    | Class                |
| `S`    | Struct               |
| `E`    | Enum                 |
| `T`    | Typedef              |
| `I`    | Identifier           |
| `B`    | Tuple                |

### Type Modifiers

| Code | Modifier    |
|------|-------------|
| x    | const       |
| Ng   | wild        |
| O    | shared      |
| y    | immutable   |

### Call Conventions

| Code | Convention  |
|------|-------------|
| F    | D (extern(D)) |
| U    | C (extern(C)) |
| W    | Windows     |
| R    | C++         |
| Y    | Objective-C |

### Function Attributes

| Code | Attribute |
|------|-----------|
| Na   | pure      |
| Nb   | nothrow   |
| Nc   | ref       |
| Nd   | property  |
| Ne   | trusted   |
| Nf   | safe      |
| Ni   | @nogc     |
| Nj   | return    |
| Nk   | scope (param modifier) |
| Nl   | scope     |
| Nm   | @live     |

### Parameter Modifiers

| Prefix | Meaning |
|--------|---------|
| `I` | in      |
| `J` | out     |
| `K` | ref     |
| `L` | lazy    |
| `M` | scope   |
| `Nk` | return  |

## Calling Conventions

### extern(C) and extern(D)

Match the C calling convention of the host system's C compiler, except extern(D) on Windows x86 has its own convention described below.

### Windows x86 Calling Convention

**Register rules:**
- **EAX, ECX, EDX**: Scratch registers, destroyed by callee
- **EBX, ESI, EDI, EBP**: Must be preserved across calls
- **EFLAGS**: Destroyed except direction flag (must be forward)
- **FPU stack**: Must be empty when calling
- **FPU control word**: Must be preserved

**Return values:**

| Type | Return Location |
|------|-----------------|
| bool, byte, ubyte, short, ushort, int, uint, pointer, Object, interfaces | EAX |
| long, ulong | EDX:EAX (EDX = high half) |
| float, double, real, ifloat, idouble, ireal | ST0 |
| cfloat, cdouble, creal | ST1:ST0 (real:imaginary) |
| Dynamic arrays | EDX = pointer, EAX = length |
| Associative arrays | EAX |
| Delegates | EDX = function ptr, EAX = context ptr |
| 1, 2, 4 byte structs/arrays | EAX |
| 8 byte structs/arrays | EDX:EAX |
| Other sized structs/arrays | Via hidden pointer argument |
| Constructors | EAX (this pointer) |

**Parameter passing (non-variadic):**
- Parameters pushed most significant first, as multiples of 4 bytes
- Last parameter passed in EAX if it fits, is not a 3-byte struct, and is not floating point
- `out` and `ref` passed as pointers; static arrays as pointers to first element
- `real` pushed as 10 bytes (Windows) or 12 bytes (Linux); `creal` as 20 or 24 bytes
- Callee cleans the stack

**Variadic functions (`type[]` style):** Variadic part converted to dynamic array; rest same as non-variadic.

**Variadic functions (`...` C-style):** Caller cleans stack. Parameters pushed right-to-left.

## Exception Handling

### Windows x86
Conforms to Microsoft Windows Structured Exception Handling (SEH) conventions.

### Linux
Conforms to DWARF Exception Handling conventions.

### x64
Uses static address range/handler tables (not compatible with MSVC x64 EH tables). Stack walking assumes EBP/RBP frame convention. Every function with EH table entries must use the EBP/RBP convention.

Each function with exception handlers gets an EH table entry with:
- **addressRange**: Address range of the function
- **numberOfHandlers**: Number of catch handlers
- **handlers**: Array of handler entries, each with:
  - **class**: Pointer to the exception class (TypeInfo)
  - **handler**: Address of the catch block
  - **filter**: Address of the filter function (for `catch` with filters)