# Type Qualifiers

Type qualifiers modify types by applying a TypeCtor: `const`, `immutable`, `shared`, and `inout`. Each applies transitively to all subtypes.

## Immutable

`immutable` marks data that cannot change. Once constructed, immutable values remain the same for the program's lifetime. Immutable data can be placed in read-only memory and enables compiler optimizations.

### Immutable as Storage Class

```d
immutable int x = 3;
x = 4;  // error: x is immutable

immutable y = 4;  // type inferred as immutable(int)
```

Non-local immutable declarations must have compile-time initializers. Local (non-static) immutables are evaluated at runtime.

### Transitivity

Immutability is transitive: data reachable through an immutable reference is also immutable:

```d
immutable char[] s = "foo";
s[0] = 'a';  // error: s[] is immutable
s = "bar";   // error: s itself is immutable
```

### Immutable as Type Qualifier

Use parentheses to apply `immutable` to part of a type:

```d
immutable(char)[] s = "hello";  // elements are immutable, reference is mutable
s[0] = 'b';  // error: s[] is immutable
s = null;    // ok: s itself is mutable
```

Transitivity through pointers:
```d
immutable(char*)** p = ...;
p = ...;    // ok: p is mutable
*p = ...;   // ok: *p is mutable
**p = ...;  // error: **p is immutable
***p = ...; // error: ***p is immutable
```

### Creating Immutable Data

1. **String literals** are always immutable:
```d
auto s = "hello";  // s is immutable(char)[5]
```

2. **Cast to immutable** (programmer must ensure no mutable aliases remain):
```d
char[] s = ['a'];
immutable(char)[] p = cast(immutable)s;  // ok if s is no longer used
s[0] = 'c';  // undefined behavior

// Safe: .dup creates unique reference
immutable(char)[] q = cast(immutable)s.dup;
```

3. **`.idup`** creates an immutable copy of an array:
```d
auto p = s.idup;  // immutable copy
```

**Warning**: `.dup` only duplicates the top level. For nested arrays, duplicate each level.

### Casting Away Immutable

Qualifiers can be removed with a cast, but mutating the data is **undefined behavior**:

```d
immutable int* p = ...;
int* q = cast(int*)p;
*q = 3;  // undefined behavior
```

**Undefined Behavior**: Casting away `const` and then mutating, even if the underlying data is mutable. The compiler may assume `const` references are never modified.

## Const

`const` is like `immutable`, but forms a **read-only view**: the data cannot be modified through the `const` reference, but other aliases may change it.

## Member Function Qualifiers

`const`, `immutable`, `shared`, and `inout` on member functions apply to the hidden `this` parameter:

```d
struct S
{
    int x;

    void foo() immutable
    {
        x = 4;  // error: x is immutable through this
    }
}
```

**Note**: `immutable` on the left of a method applies to `this`, not the return type:
```d
immutable int[] bar()    // this is immutable, return type is mutable
immutable(int[]) bar()   // this is mutable, return type is immutable
immutable(int[]) bar() immutable  // both immutable
```

## Inout

`inout` is a wildcard qualifier that eliminates the need for function overloads across const/immutable/mutable:

```d
// Instead of three overloads:
int[] slice(int[] a, int x, int y) { return a[x .. y]; }
const(int)[] slice(const(int)[] a, int x, int y) { return a[x .. y]; }
immutable(int)[] slice(immutable(int)[] a, int x, int y) { return a[x .. y]; }

// Use one inout function:
inout(int)[] slice(inout(int)[] a, int x, int y) { return a[x .. y]; }
```

`inout` stands in for mutable, `const`, `immutable`, `inout`, or `inout const`. At the call site, `inout` resolves to match the argument's qualifier:

```d
int[] ma;
const(int)[] ca;
immutable(int)[] ia;

inout(int)[] foo(inout(int)[] a) { return a; }

int[] x = foo(ma);              // inout resolves to mutable
const(int)[] y = foo(ca);       // inout resolves to const
immutable(int)[] z = foo(ia);   // inout resolves to immutable
```

### Inout Conversion Rules

- `inout` can implicitly convert to `const` or `inout const`, but not to mutable or immutable
- `inout` cannot be cast in `@safe` functions
- `shared` types cannot be matched with `inout`

### Common Qualifier Matching

When multiple `inout` parameters exist, the common qualifier is determined:

|               | mutable | const | immutable | inout | inout const |
|---------------|---------|-------|-----------|-------|-------------|
| mutable (m)   | m       | c     | c         | c     | c           |
| const (c)     | c       | c     | c         | c     | c           |
| immutable (i) | c       | c     | i         | wc    | wc          |
| inout (w)     | c       | c     | wc        | w     | wc          |
| inout const   | c       | c     | wc        | wc    | wc          |

## Shared

`shared` marks mutable data intended to be accessed from multiple threads. It prevents unsynchronized reads/writes that would cause data races. `shared` is transitive.

```d
shared int x;
shared(int)* p = &x;
// int* q = p;  // error: q is not shared
```

### Atomic Operations

Use `core.atomic` for thread-safe access:

```d
import core.atomic;

shared int x;

void fun()
{
    x.atomicOp!"+="(1);  // atomic increment
    x.atomicStore(5);    // atomic write
    int y = x.atomicLoad();  // atomic read
}
```

Use `-preview=nosharedaccess` to detect non-atomic shared access as errors.

### Casting Away Shared

Cast away `shared` while holding a lock:

```d
shared T* x;

void fun()
{
    synchronized
    {
        T* p = cast(T*)x;
        // operate on *p safely
    }
}
```

### Shared vs Thread-Local Storage

- Global `shared` variables are in common storage (accessible across threads)
- Global mutable variables are in thread-local storage by default

### Creating Shared Objects

Cast to `shared` only if the source data won't be accessed for the lifetime of the cast result:

```d
@trusted shared(C) create()
{
    auto c = new C;
    // work with c without it escaping
    return cast(shared)c;  // OK
}
```
