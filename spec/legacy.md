# Legacy Code

To maintain compatibility with older D code, many legacy features remain
supported. This page describes each legacy feature that is supported,
with a suggestion of how to modernize the code.

| **Feature**                                                                           | **Summary**                                                                                                                                                              |
|---------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`body` keyword](#body)     | `body` after a contract statement - use `do` instead |
| `alias` target first syntax | use `alias name = target` instead.                                                                             |
| Struct/union postblit                                                                 | use a [copy constructor](../spec/struct.html#struct-copy-constructor) instead.                                                                                           |
| [Aliasing an instance member](#alias-instance-member)                                 | use `typeof(instance).member` instead.                                                                         |

Legacy Features

## `body` keyword

`body` was a
keyword used to specify a function/method's body after a contract
statement:

``` d_code
class Foo
{
    void bar(int i)
    in { assert(i >= 42); }
    body { /* Do something interesting */ }

    string method(string s)
    out(v) { assert(v.length == s.length); }
    body { /* Do something even more interesting */ }

    void noBody() { /* No contracts, no body */ }
}
```

### Corrective Action

Use the `do`
keyword instead (introduced in v2.075.0):

``` d_code
void bar(int i)
in { assert(i >= 42); }
do { /* Look ma, no body! */ }
```

**Rationale:** The
`body` keyword
was only used for this single purpose. Since D grammar aims to be
context free, this common word was reserved, which led to frequent
trouble for people interfacing with other languages (e.g. javascript) or
auto-generating code.

## Aliasing an instance member

E.g. `alias a = instance.field;`. Such an alias actually aliases a member of the
instance's *type*, not the instance member itself. That could be
confusing. Instead, alias a member of the type.

**Note:** Aliasing
`this.member`
and
`super.member`
are valid inside methods.

``` d_code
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
        assert(&a is &b); // passes
        assert(&b !is &that.v);
    }
}
```
