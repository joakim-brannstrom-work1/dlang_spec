# D Arrays Reference

## Overview

D has four kinds of arrays:

| Syntax | Description |
|--------|-------------|
| `type[integer]` | Static array |
| `type[]` | Dynamic array |
| `type*` | Pointer array |
| `type[type]` | Associative array (hash map) |

## Static Arrays

Static arrays have a length fixed at compile time:

```d
int[3] s;
```

Key properties:
- Total size cannot exceed 16MB
- A dimension of 0 is allowed (no space allocated)
- Value types — passed and returned by value
- `.length` is a compile-time constant
- Out-of-bounds indexing is a compile-time error

## Dynamic Arrays

Dynamic arrays consist of a length and a pointer to the array data:

```d
int[] a;
```

Key properties:
- Multiple dynamic arrays can share all or part of the same data
- Indexing is bounds-checked (runtime error if out of bounds)
- Preferred over pointer arrays for safety

## Pointer Arrays

Pointers can manipulate contiguous memory but have no associated length:

```d
int* p;
```

Key properties:
- No bounds checking — accessing beyond the array is undefined behavior
- Not `@safe` due to pointer arithmetic
- Used for C interoperability and specialized systems work

## Declarations

Declarations read right to left:

```d
int[] a;      // dynamic array of ints
int[4][3] b;  // array of 3 arrays of 4 ints each
int[][5] c;   // array of 5 dynamic arrays of ints
int*[]*[3] d; // array of 3 pointers to dynamic arrays of pointers to ints
int[]* e;     // pointer to dynamic array of ints
```

## Array Initialization

Array literals initialize arrays:

```d
auto a1 = [1, 2, 3];  // type is int[]
auto a2 = [1u, 2, 3]; // type is uint[]
int[2] a3 = [1, 2];   // type is int[2]
```

Array literals can be passed directly:

```d
void f(int[] a);

f([1, 2]); // pass 2 elements
f([]);     // pass an empty array
```

## Array Properties

Both static and dynamic arrays support:

| Property | Description |
|----------|-------------|
| `.length` | Number of elements (compile-time for static, runtime for dynamic) |
| `.ptr` | Pointer to first element (not `@safe`) |
| `.dup` | Create a copy as a dynamic array (strips immutability/const) |
| `.idup` | Create an immutable copy |

Static arrays also have:
| Property | Description |
|----------|-------------|
| `.init` | Array literal with each element initialized to type's `.init` |
| `.sizeof` | Total bytes (length × element size) |
| `.tupleof` | Returns an lvalue sequence of each element |

Dynamic arrays also have:
| Property | Description |
|----------|-------------|
| `.init` | Returns `[]` (empty array) |
| `.sizeof` | Size of the reference (8 on 32-bit, 16 on 64-bit) |
| `.capacity` | Length array can grow to without reallocating |

## Array Comparisons

- `a == b` compares lengths and elements (deep equality)
- `a is b` compares `.ptr` and `.length` (identity — same underlying data)

```d
int[3] s = [1, 2, 3];
int[] a = [1, 2, 3];

assert(s == a);   // deep equality
assert(s !is a);  // different memory
```

## Assignment

- Dynamic array assignment copies the reference (not the data)
- Static array assignment copies all elements
- Assigning dynamic to static requires matching lengths (runtime check)

```d
int[3] s;
int[] a;

s = [1, 2, 3];    // OK
s = a;             // OK if a.length == 3, else RangeError

a = s;             // a becomes a slice of s (no copy)
assert(a.ptr == s.ptr);
```

## Indexing

Access elements by index with bounds checking:

```d
auto a = [1, 2, 3];
assert(a[0] == 1);
assert(a[2] == 3);
a[2] = 4;

// a[3] // runtime error (unless bounds checks disabled)
```

Static arrays check bounds at compile time; dynamic arrays at runtime.

## Pointer Arithmetic

Pointers support arithmetic but no bounds checking:

```d
int[] a = [1, 2, 3];
int* p = a.ptr;

p[2] = 4;
assert(a[2] == 4);

p++; // point to a[1]
assert(*p == 2);
```

## Slicing

Slicing creates a subarray reference without copying data:

```d
int[3] a = [4, 5, 6];
int[] b = a[1..3]; // b contains [5, 6], shares memory with a

a[2] = 3;
assert(b == [5, 3]); // b reflects the change
```

- Syntax: `array[start..end]` — end is exclusive
- `array[]` is shorthand for the full slice
- Slicing produces a dynamic array

Convert pointers to bounds-checked arrays:

```d
int* p = &a[2];
int[] b = p[0..8]; // bounds-checked view
```

## The `$` Length Symbol

Within indexing or slicing, `$` represents the array's length:

```d
int[4] foo;
int[] bar;

bar = foo[0 .. $];    // same as foo[0 .. foo.length]
int last = bar[$ - 1]; // last element
```

`$` is only valid inside `[]` expressions and not available for pointers.

## Array Copying

Slice assignment copies elements:

```d
int[3] s, t;

s[] = t;           // copy all elements
s[1..2] = t[0..1]; // copy one element
s[0..2] = t[1..3]; // copy two elements
```

Setting all elements to a scalar:

```d
s[] = 3;  // all elements become 3
```

**Overlapping copies are errors** — D disallows them for parallel optimization safety. Use `std.algorithm.copy` for overlapping copies:

```d
import std.algorithm;
int[] s = [1, 2, 3, 4];
copy(s[1..3], s[0..2]); // overlapping copy
assert(s == [2, 3, 3, 4]);
```

## Concatenation

The `~` operator concatenates arrays, always creating a new copy:

```d
int[] a = [1, 2];
assert(a ~ 3 == [1, 2, 3]);      // array + single value
assert(a ~ [3, 4] == [1, 2, 3, 4]); // two arrays
```

The `~=` operator appends:

```d
a ~= b; // equivalent to a = a ~ b
```

Appending may reuse existing capacity (see capacity section).

## Vector Operations

Array-wide operations using slice syntax on the left side:

```d
int[3] a = 0;
int[] b = [1, 2, 3];

a[] += 10 - (b[] ^^ 2);
assert(a == [9, 6, 1]);
```

Supported operations:
- Unary: `-`, `~`
- Add: `+`, `-`
- Mul: `*`, `/`, `%`
- Bitwise: `^`, `&`, `|`
- Pow: `^^`

Constraints:
- Left and right slices must be the same length
- Slices must not overlap
- Overloaded operators must be `pure nothrow @nogc`
- Execution order is implementation-defined (may be parallel)
- Expected to leverage SIMD/vector instructions

## Multidimensional Arrays

**Jagged arrays** (dynamic): array of pointers to arrays — rows can vary in size:

```d
double[][] matrix; // jagged, non-contiguous
```

**Dense arrays** (static): contiguous rectangular block:

```d
double[6][3] matrix = 0; // 6 rows × 3 columns, contiguous
```

Note: declaration dimensions are right-to-left, but indexing is left-to-right:

```d
matrix[2][5] = 3.14; // row 2, column 5
```

## Dynamic Array Resizing

Set `.length` to resize:

```d
array.length = 7;
```

- If shrinking: no reallocation, just changes length
- If growing: reallocates in place if possible, new elements are default-initialized
- Equivalent to `array = array[0..7]` when shrinking

Reallocation behavior:
- Runtime tries to resize in place to avoid copying
- Copies if: not GC-allocated, no spare capacity, or would overwrite another slice's data

```d
char[] a = new char[20];
char[] b = a[0..10];
char[] c = a[10..20];

b.length = 15; // reallocates (would overwrite c)
c.length = 12; // may reallocate in place if space allows
```

Use `.dup` to guarantee a unique array before resizing.

## Capacity and Reserve

`.capacity` returns the maximum length an array can grow to without reallocating:

```d
int[] a;
a.length = 3;
assert(a.capacity >= 3);
```

Capacity is zero if:
- Not GC-allocated memory
- An element has been stored after the slice

`reserve()` requests minimum capacity:

```d
int[] array;
const size_t cap = array.reserve(10);
assert(cap >= 10);
assert(array.length == 0); // length unchanged

array ~= [1, 2, 3]; // grows in place, no reallocation
```

`assumeSafeAppend()` regains capacity after shrinking (use with caution):

```d
int[] a = [1, 2, 3];
a.length--;
assert(a.capacity == 0);
a.assumeSafeAppend();
assert(a.capacity >= 3);
```

**Best practice**: Avoid heavy `.capacity` use in performance-critical code. Use `std.array.Appender` for efficient array building.

## Bounds Checking

Indexing outside bounds throws `ArrayIndexError` at runtime (or compile-time for static arrays). Programs must not rely on bounds checking for correctness — it can be disabled with compiler flags.

## Default Initialization

- Dynamic arrays default to `null` (length 0, ptr null)
- Static arrays are zero-initialized
- Pointer arrays are not automatically initialized

## The `.ptr` Property

Returns a pointer to the first element. Not `@safe` because:
- May be a dangling pointer if length is zero
- Empty dynamic arrays have `.ptr == null`
- Zero-length static arrays may have non-null `.ptr`

```d
int[] a;
assert(a.ptr is null);

int[0] z;
assert(z.ptr !is null); // static array has stack address
```
