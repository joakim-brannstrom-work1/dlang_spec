# Introduction

D is a general-purpose systems programming language with a C-like syntax that compiles to native code. It is statically typed and supports both automatic (garbage collected) and manual memory management. D programs are structured as modules that can be compiled separately and linked with external libraries to create native libraries or executables.

## Compilation Phases

The compilation process is divided into multiple independent phases:

1. **Source character set** - The source file is checked for encoding. 7-bit ASCII and UTF encodings are accepted.
2. **Script line** - If the first line starts with `#!`, that line is ignored.
3. **Lexical analysis** - The source file is divided into a sequence of tokens.
4. **Syntax analysis** - The sequence of tokens is parsed to form syntax trees.
5. **Semantic analysis** - The syntax trees are traversed to declare variables, load symbol tables, assign types, and determine the meaning of the program.
6. **Optimization** - An optional pass that attempts to rewrite the program in a semantically equivalent, more performant version.
7. **Code generation** - Instructions are selected from the target architecture to implement the semantics. The typical result is an object file suitable for input to a linker.

## Memory Model

The *byte* is the fundamental unit of storage. Each byte has 8 bits and is stored at a unique address. A *memory location* is a sequence of one or more bytes of the exact size required to hold a scalar type. Multiple threads can access separate memory locations without interference.

Memory locations come in three groups:

1. **Thread-local memory locations** - accessible from only one thread at a time
2. **Immutable memory locations** - cannot be written to during their lifetime; can be read by multiple threads without synchronization
3. **Shared memory locations** - accessible from multiple threads

### Undefined Behavior

- Allowing multiple threads to access a thread-local memory location results in undefined behavior
- Writing to an immutable memory location during its lifetime results in undefined behavior
- Writing to a shared memory location in one thread while other threads read or write to the same location is undefined behavior unless all reads and writes are synchronized

Execution of a single thread on thread-local and immutable memory locations is *sequentially consistent*.

### Memory Transfers

- A memory location can be transferred from thread-local to immutable or shared if there is only one reference
- A memory location can be transferred from shared to immutable or thread-local if there is only one reference
- A memory location can be temporarily transferred from shared to local if synchronization prevents other threads from accessing it during the operation

## Objects

An *object* is created in the following circumstances:
- A definition
- A `NewExpression`
- A temporary is created
- Changing which field of a union is active

An object spans a sequence of memory locations which may or may not be contiguous. Its lifetime encompasses construction, destruction, and the period in between. Each object has a type determined either statically or by runtime type information.

Objects can be composed into a *composed object*. Objects that make up a composed object are *subobjects*. An object that is not the subobject of another object is a *complete object*. The lifetime of a subobject is always within the lifetime of the complete object to which it belongs.

An object's address is the address of the first byte of the first memory location for that object. Object addresses are distinct unless one object is nested within the other.

## Arithmetic

### Integer Arithmetic

Integer arithmetic is performed using [two's complement](https://en.wikipedia.org/wiki/Two%27s_complement) math. Integer overflow is not checked for.

### Floating Point Arithmetic

Floating point arithmetic is performed using [IEEE-754 floating point math](https://en.wikipedia.org/wiki/IEEE_754).
