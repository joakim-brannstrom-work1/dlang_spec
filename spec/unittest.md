# Unit Tests

```bnf
UnitTest:
    unittest BlockStatement
```

Unit tests are a builtin framework of test cases applied to a module to determine if it is working properly. A D program can be run with unit tests enabled or disabled.

## Syntax

A unit test is defined as:

```d
unittest
{
    ...test code...
}
```

Individual tests use [AssertExpressions](../spec/expression.html#AssertExpression). Unlike assert expressions elsewhere, the assert is not assumed to hold, and upon assert failure the program is still in a defined state.

## Execution

- There can be any number of unit test functions in a module, including within struct, union and class declarations.
- Unit tests are executed in **lexical order**.
- When enabled, unit tests run after all static initialization is complete and before the `main()` function is called.

## Example

```d
class Sum
{
    int add(int x, int y) { return x + y; }

    unittest
    {
        Sum sum = new Sum;
        assert(sum.add(3,4) == 7);
        assert(sum.add(-2,0) == -2);
    }
}
```

## Version Identifier

When unit tests are enabled, the [version identifier](../spec/version.html#PredefinedVersions) `unittest` is predefined.

## Attributes

A unittest may be attributed with any of the global function attributes. This is useful for verifying attributes on template functions:

```d
void myFunc(T)(T[] data)
{
    if (data.length > 2)
        data[0] = data[1];
}

@safe nothrow unittest
{
    auto arr = [1,2,3];
    myFunc(arr);
    assert(arr == [2,2,3]);
}
```

This verifies that `myFunc` contains only `@safe`, `nothrow` code. Attaching these attributes to `myFunc` itself would prevent instantiation with types that have `@system` or throwing code in their methods. The above idiom allows instantiation with such types while verifying the code within `myFunc` itself is safe and nothrow.

## Implementation Defined Behaviors

1. If unit tests are not enabled, the implementation is not required to check the *UnitTest* for syntactic or semantic correctness (to reduce compile time). The tokens must still be valid.
2. The presentation of unit test results to the user.
3. The method used to enable or disable unit tests. A compiler switch such as **-unittest** is suggested.
4. The order in which modules are called to run their unit tests.
5. Whether the program stops on the first unit test failure, or continues running.

## Best Practices

1. Using unit tests in conjunction with coverage testing (such as **-cov**) is effective.
2. A unit test for a function should appear immediately following it.

## Documented Unittests

Documented unittests allow the developer to deliver code examples to the user, while automatically verifying that the examples are valid. This avoids outdated documentation.

If a declaration is followed by a documented unittest, the code in the unittest will be inserted in the **example** section of the declaration:

```d
/// Math class
class Math
{
    /// add function
    static int add(int x, int y) { return x + y; }

    ///
    unittest
    {
        assert(Math.add(5, 7) == 12);
    }
}
```

The `///` comment before `unittest` marks it as a documented unittest, making it appear in generated documentation.
