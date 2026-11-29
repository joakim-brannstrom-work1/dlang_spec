# Vector Extensions

CPUs often support specialized vector types and vector operations (a.k.a. *media instructions*). Vector types are a fixed array of floating or integer types, and vector operations operate simultaneously on them.

Specialized *Vector* types provide access to them.

The *VectorBaseType* must be a Static Array. The *VectorElementType* is the unqualified element type of the static array. The dimension of the static array is the number of elements in the vector.

**Implementation Defined:** Which vector types are supported depends on the target. The implementation is expected to only support the vector types and operations that are implemented in the target's hardware.

**Rationale:** Emulating unsupported vector types and operations can exhibit such poor performance that the user is likely better off selecting a different algorithm than relying on emulation.

**Best Practices:** Use the declarations in `core.simd` instead of the language *Vector* grammar.

## core.simd

Vector types and operations are introduced by importing `core.simd`:

```d
import core.simd;
```

**Implementation Defined:** These types and operations will be the ones defined for the architecture the compiler is targeting. If a particular CPU family has varying support for vector types, an additional runtime check may be necessary. The compiler does not emit runtime checks; those must be done by the programmer.

**Implementation Defined:** Depending on the target architecture, compiler flags may be required to activate support for SIMD types.

The types defined will all follow the naming convention:

```bnf
typeNN
```

where *type* is the vector element type and *NN* is the number of those elements in the vector type. The type names will not be keywords.

## Vector Type Properties

Vector types have the property:

| Property | Description |
|----------|-------------|
| `.array` | Returns static array representation |

Vectors support the following properties based on the vector element type. The value produced is that of a vector of the same type with each element set to the value corresponding to the property value for the element type.

### Integral Vector Type Properties

| Property | Description |
|----------|-------------|
| `.min` | minimum value |
| `.max` | maximum value |

### Floating Point Vector Type Properties

| Property | Description |
|----------|-------------|
| `.epsilon` | smallest increment to the value 1 |
| `.infinity` | infinity value |
| `.max` | largest representable value that is not infinity |
| `.min_normal` | smallest representable value that is not 0 |
| `.nan` | NaN value |

## Conversions

Vector types of the same size (number_of_elements * size_of_element) can be implicitly converted among each other, this is done as a reinterpret cast (a type paint). Vector types can be cast to their *VectorBaseType*.

Integers and floating point values can be implicitly converted to their vector equivalents:

```d
int4 v = 7;
v = 3 + v;   // add 3 to each element in v
```

## Element Access

They cannot be accessed directly, but can be when converted to an array type:

```d
int4 v;
(cast(int*)&v)[3] = 2;   // set 3rd element of the 4 int vector
(cast(int[4])v)[3] = 2;  // set 3rd element of the 4 int vector
v.array[3] = 2;          // set 3rd element of the 4 int vector
v.ptr[3] = 2;            // set 3rd element of the 4 int vector
```

## Compile-Time Detection

If vector extensions are implemented, the `D_SIMD` version identifier is set.

Whether a type exists or not can be tested at compile time with an *IsExpression*:

```d
static if (is(typeNN))
    ... yes, it is supported ...
else
    ... nope, use workaround ...
```

Whether a particular operation on a type is supported can be tested at compile time with:

```d
float4 a,b;
static if (__traits(compiles, a+b))
    ... yes, add is supported for float4 ...
else
    ... nope, use workaround ...
```

For runtime testing to see if certain vector instructions are available, see the functions in `core.cpuid`.

A typical workaround for unsupported vector operations would be to use scalar operations.
