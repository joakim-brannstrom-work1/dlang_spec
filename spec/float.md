# Floating-Point

## Precision

Floating-point operations and intermediate values may use greater precision than the operand types. The type specifies minimum precision, not maximum.

- On Intel x86, intermediate calculations may use full 80-bit extended precision
- Floating-point constant folding is done in `real` or greater precision
- Always follows IEEE-754 rules with round-to-nearest

## Constant Folding

Floating-point constants are internally represented in at least `real` precision. Extra precision is available for constant folding, and committing to result precision is done as late as possible:

```d
const float f = 0.2f;
writeln(f - 0.2);  // prints 0 (constant folded at high precision)

static float f2 = 0.2f;
writeln(f2 - 0.2);  // prints 2.98023e-09 (not constant folded)
```

Hex floating-point constants can represent exact bit patterns unaffected by rounding:

```d
const float f = 0x1.99999ap-3f;  // exact representation of 0.2f
```

## Compiler Optimizations

Different compiler settings, optimization levels, and inlining can affect constant folding opportunities, so floating-point results may vary.

## Rounding Modes

IEEE 754 defines 4 rounding modes, accessible via `core.stdc.fenv`. If the rounding mode is changed within a function, it must be restored before exit.

## IEEE 754 Status Flags

| Flag | Description |
|------|-------------|
| `FE_INVALID` | Invalid operation |
| `FE_DENORMAL` | Denormal operand |
| `FE_DIVBYZERO` | Division by zero |
| `FE_OVERFLOW` | Overflow |
| `FE_UNDERFLOW` | Underflow |
| `FE_INEXACT` | Inexact result |

Accessed via `core.stdc.fenv`.

## Disallowed Transformations

The following transformations are not allowed because they may produce different results under IEEE rules:

| Transformation | Reason |
|---|---|
| `x + 0 → x` | Invalid if x is -0 |
| `x - 0 → x` | Invalid if x is ±0 with rounding toward -∞ |
| `-x ↔ 0 - x` | Invalid if x is +0 |
| `x - x → 0` | Invalid if x is NaN or ±∞ |
| `x - y ↔ -(y - x)` | (1-1=+0) whereas -(1-1)=-0 |
| `x * 0 → 0` | Invalid if x is NaN or ±∞ |
| `x / c ↔ x * (1/c)` | Only valid if (1/c) yields exact result |
| `x != x → false` | Invalid if x is NaN |
| `x == x → true` | Invalid if x is NaN |
| `x !op y ↔ !(x op y)` | Invalid if x or y is NaN |

Transformations that alter side effects are also invalid.

## Key Types

| Type | Size | Description |
|------|------|-------------|
| `float` | 32-bit | Single precision (IEEE 754 binary32) |
| `double` | 64-bit | Double precision (IEEE 754 binary64) |
| `real` | Platform | Extended precision (80-bit on x86, 64-bit on x64) |

## Special Values

- `NaN` (Not a Number): result of invalid operations (0/0, sqrt(-1))
- `+∞` and `-∞`: overflow or division by zero
- `+0` and `-0`: signed zeros

## Best Practices

1. Use hex floating-point constants (`0x1.99999ap-3f`) for exact bit patterns
2. Don't rely on floating-point equality comparisons
3. Be aware that `const` vs `static` affects constant folding
4. Restore rounding mode before function exit if changed
5. Use `core.stdc.fenv` for rounding mode and status flag control
