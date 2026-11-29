# Associative Arrays

Associative arrays have an index that is not necessarily an integer, and can be sparsely populated. The index for an associative array is called the *key*, and its type is called the *KeyType*.

## Declaration

Associative arrays are declared by placing the *KeyType* within the `[]` of an array declaration:

```d
int[string] aa;   // Associative array of ints indexed by string keys
aa["hello"] = 3;  // set value associated with key "hello" to 3
int value = aa["hello"];  // lookup value from a key
```

Neither the *KeyType*s nor the element types can be function types or `void`.

**Note:** Associative arrays do not preserve the order of keys. In a `foreach` loop, the iteration order is typically unspecified.

## Literals

```d
auto aa = [21u: "he", 38: "ho", 2: "hi"];
// Type is string[uint]
```

## Key Operations

### Setting Values

```d
string[int] aa;
aa[1] = "hello";  // creates new entry or updates existing
```

When the key doesn't exist, a new entry is allocated and initialized. When the key exists, normal assignment occurs.

### Reading Values

```d
string s = aa[1];  // throws RangeError if key doesn't exist
```

### Checking Key Existence (in expression)

The `in` expression yields a pointer to the value if the key exists, or `null` if not:

```d
int* p;
p = "hello" in aa;
if (p !is null) {
    *p = 4;  // update value
}
```

### Removing Keys

```d
bool removed = aa.remove("hello");  // returns true if key existed
aa.clear();  // removes all keys
```

### require()

Constructs a new value if the key doesn't exist, avoiding multiple lookups:

```d
class C {}
C[string] aa;

auto a = aa.require("a", new C);  // lookup "a", construct if not present
```

### update()

Constructs a new value or updates an existing one via delegates:

```d
int[string] aa;

// create
aa.update("key",
    () => 1,           // create delegate (executed if key missing)
    (int) {}           // update delegate (not executed)
);

// update value by ref
aa.update("key",
    () => 0,           // create delegate (not executed)
    (ref int v) { v += 1; }  // update delegate
);
```

## Key Type Requirements

### Class Keys

Classes used as *KeyType* must override:

```d
override size_t toHash() @trusted nothrow;
override bool opEquals(Object o);
```

Example:
```d
class Foo {
    int a, b;

    override size_t toHash() { return a + b; }

    override bool opEquals(Object o) {
        Foo foo = cast(Foo) o;
        return foo && a == foo.a && b == foo.b;
    }
}
```

### Struct Keys

For structs, a default mechanism computes hash and comparisons based on fields. Custom mechanisms can be provided:

```d
size_t toHash() const @safe pure nothrow;
bool opEquals(ref const typeof(this) s) const @safe pure nothrow;
```

Example:
```d
import std.string;

struct MyString {
    string str;

    size_t toHash() const @safe pure nothrow {
        size_t hash;
        foreach (char c; str)
            hash = (hash * 9) + c;
        return hash;
    }

    bool opEquals(ref const MyString s) const @safe pure nothrow {
        return std.string.cmp(this.str, s.str) == 0;
    }
}
```

### Important Rules

1. `toHash()` must consistently return the same value when `opEquals()` returns true
2. `opCmp` is **not** used for equality checks by associative arrays
3. Use attributes `@safe`, `@nogc`, `pure`, `const`, and `scope` on `toHash()` and `opEquals()` overrides when possible

## Struct Assignment Behavior

When assigning to an AA with struct values:

```d
struct S {
    int val;
    void opAssign(S rhs) { this.val = rhs.val * 2; }
}

S[int] aa;
aa[1] = S(10);  // first: initializes entry (val == 10)
aa[1] = S(10);  // second: calls opAssign (val == 20)
```

If the struct has an implicit constructor from the assigned value type:

```d
struct S {
    int val;
    this(int v) { this.val = v; }
    void opAssign(int v) { this.val = v * 2; }
}

S[int] aa;
aa[1] = 10;  // first: rewritten to aa[1] = S(10); (val == 10)
aa[1] = 10;  // second: rewritten to aa[1].opAssign(10); (val == 20)
```

## Iteration

```d
foreach (key, value; aa) {
    writeln(key, " -> ", value);
}

// Keys only
foreach (key; aa.keys) {
    writeln(key);
}

// Values only
foreach (value; aa.values) {
    writeln(value);
}
```

## Properties

- `.length` - number of elements
- `.keys` - range of keys
- `.values` - range of values

## Best Practices

1. Use `in` expression to check key existence before reading
2. Override `toHash()` and `opEquals()` consistently for custom keys
3. Use `require()` to avoid double lookups when constructing values
4. Use `update()` for atomic create-or-update operations
5. Mark hash functions with `@safe`, `@nogc`, `pure`, `nothrow`
