# Legacy Code

To maintain compatibility with older D code, many legacy features remain supported. This page describes each legacy feature with suggestions on how to modernize the code.

## Legacy Features Summary

| Feature | Modern Replacement |
|---------|-------------------|
| `body` keyword after contract | Use `do` instead |
| `alias` target first syntax | Use `alias name = target` instead |
| Struct/union postblit | Use a copy constructor instead |
| Aliasing an instance member | Use `typeof(instance).member` instead |

## `body` keyword

`body` was a keyword used to specify a function/method's body after a contract statement:

```d
class Foo
{
    void bar(int i)
    in { assert(i >= 42); }
    body { /* Do something interesting */ }

    string method(string s)
    out(v) { assert(v.length == s.length); }
    body { /* Do something even more interesting */ }
}
```

### Corrective Action

Use the `do` keyword instead (introduced in v2.075.0):

```d
void bar(int i)
in { assert(i >= 42); }
do { /* Look ma, no body! */ }
```

**Rationale:** The `body` keyword was only used for this single purpose. Since D grammar aims to be context free, this common word was reserved, which led to frequent trouble for people interfacing with other languages (e.g. JavaScript) or auto-generating code.

## Aliasing an instance member

E.g. `alias a = instance.field;`. Such an alias actually aliases a member of the instance's *type*, not the instance member itself. That could be confusing. Instead, alias a member of the type.

**Note:** Aliasing `this.member` and `super.member` are valid inside methods.

```d
struct Bar
{
    Foo f;
    alias v = f.v; // Error, use `typeof(f).v`
}

struct Foo
{
    int v;
    void test(Foo that) const
    {
        alias a = this.v; // OK
        alias b = that.v; // Error, use `typeof(that).v` instead
    }
}
```
