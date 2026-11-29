# Glossary

## ACC (Associated C Compiler)
The D compiler is matched to the Associated C Compiler. For example, on Win32 ImportC is matched to the Digital Mars C compiler, and can be matched to the Visual C compiler using the command line switch `-m32mscoff`. Win64 ImportC is matched to the Visual C compiler. On Posix targets, the matching C compiler is Gnu C or Clang C.

## BLIT (Block Transfer)
Also known as BLT, blit refers to copying memory byte for byte. In C, this is referred to as a memcpy operation.

## CTFE (Compile Time Function Evaluation)
Refers to the ability to execute regular D functions at compile time rather than at run time.

## Code Point
In Unicode terminology, a code point is a logical character. The range of code points is `0` through `0x10FFFF`. Only `dchar`s can store code points directly; arrays of `char` and `wchar` need to use the variable-length encodings UTF-8 and UTF-16.

## COW (Copy On Write)
COW is a memory management strategy where (usually large) reference objects are copied if they are to be modified.

## Data Race
Two or more threads writing to the same memory location. Program behavior may depend on the arbitrary sequencing of these memory accesses.

## Functor
A user-defined type (struct or class) that defines the function call operator (`opCall` in D) so it can be used similarly to a function.

## GC (Garbage Collection)
Garbage collection is the common name for the term automatic memory management. Memory can be allocated and used, and the GC will automatically free any chunks of memory no longer referred to.

## Higher-Order Function
A function that either accepts another function as a parameter, returns a function, or both.

## IES (Interpolated Expression Sequence)
A value sequence of interspersed string literals and expressions.

## IFTI (Implicit Function Template Instantiation)
Refers to the ability to instantiate a template function without having to explicitly pass in the types to the template. Instead, the types are inferred automatically from the types of the runtime arguments.

## Illegal
A code construct is illegal if it does not conform to the D language specification.

## Input Range
A type (i.e., a struct or a class) that defines the member functions `empty`, `front`, and `popFront`. Input ranges are assumed to be strictly one-pass.

## Implementation-Defined Behavior
Variation in behavior of the D language in a manner that is up to the implementor of the language. An example would be the size in bytes of a pointer.

## Lvalue
An lvalue is an abstract term referring to a value with an accessible address (through e.g. the unary `&` operator). Typical examples of lvalues include variables, constants introduced with `const` or `immutable` (but not `enum`), and elements of arrays and associative arrays. Calls to functions that return `ref` and pointer dereference expressions are also lvalues.

## NRVO (Named Return Value Optimization)
NRVO is a technique to minimize copying of struct data. Functions normally return their function return values in registers. For structs, however, they often are too big to fit in registers. The usual solution is to pass to the function a hidden pointer to a struct instance in the caller's stack frame, and the return value is copied there.

NRVO recognizes that the sole purpose of a local variable is to provide a return value, and so all references to it can be replaced with the hidden pointer. The result is written directly into the destination, instead of passing through temporary instances.

## Narrow Strings
All arrays that use `char`, `wchar`, and their qualified versions are narrow strings. (Those include `string` and `wstring`). Range-oriented functions in the standard library handle narrow strings specially by automatically decoding the UTF-encoded characters.

## opApply
A special member function used to iterate over a collection; this is used by the ForeachStatement.

## opApplyReverse
A special member function used to iterate over a collection in the reverse order; this is used by the ForeachStatement.

## POD (Plain Old Data)
Refers to a struct that contains no hidden members, has no destructor, and can be initialized and copied via simple bit copies.

## Predicate
A function or delegate returning a Boolean result. Predicates can be nullary (take no arguments), unary (take one argument), binary (take two arguments), or n-ary (take n arguments). Usually predicates are mentioned within the context of higher-order functions, which accept predicates as parameters.

## Qualifier-Convertible
A type `T` is qualifier-convertible to type `U` if and only if they only differ in qualifiers and if a reference to `T` can be implicitly converted to a reference to `U` per the language rules.

## RAII (Resource Acquisition Is Initialization)
RAII refers to the technique of having the destructor of a struct or class object called when the object goes out of scope. The destructor then releases any resources acquired by that object. RAII is commonly used for resources that are in short supply or that must have a predictable point when they are released. RAII can be used for class variables declared with the `scope` storage class.

## Rvalue
An rvalue is an abstract term referring to a value resulting from an expression that has no accessible memory address. This lack of address is only conceptual; the implementation has the liberty to store an rvalue in addressable memory. Rvalues cannot be changed and cannot be passed to (or be returned from) functions by reference.

## Sequential Consistency
Data being written in one order in one thread being visible in the same order to another thread.

## SFINAE (Substitution Failure Is Not An Error)
If template argument deduction results in a type that is not valid, that specialization of the template is not considered further. It is not a compile error.

## TMP (Template Metaprogramming)
TMP is using the template features of the language to execute programs at compile time rather than runtime.

## TLS (Thread Local Storage)
TLS allocates each thread its own instance of the global data.

## UB (Undefined Behavior)
Undefined behavior happens when an illegal code construct is executed. Undefined behavior can include random, erratic results, crashes, faulting, etc. A buffer overflow is an example of undefined behavior.

## UDA (User-Defined Attribute)
User-defined attributes are metadata attached to symbols used for compile-time reflection.

## UFCS (Uniform Function Call Syntax)
Uniform function call syntax refers to the ability to call a function as if it were a method of its first argument. For example `funct(arg)` may be written as `arg.funct()`.
