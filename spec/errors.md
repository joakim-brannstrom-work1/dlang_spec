# Errors

D uses exception handling as its standardized approach to error reporting and recovery.

## Philosophy

Errors are exceptional, unusual, and unexpected conditions not part of normal program flow. Common errors include:

- Out of memory
- Out of disk space
- Invalid file name
- I/O failures
- Unsupported system calls

## Problems with C-Style Error Handling

Traditional C error handling is ad-hoc and inconsistent:

- Returning NULL pointers
- Returning special values (0, -1)
- Error codes
- Checking `errno`
- Separate status-check functions

Issues:
- Tedious error handling code at every call site
- Errors can be silently ignored
- Clutters normal program logic
- Error handling code is error-prone and under-tested
- Difficult to propagate errors through call stacks

## D's Solution: Exceptions

All errors in D are objects derived from `Error`:

```d
class Error
{
    string msg;
    string file;
    size_t line;
    
    string toString();  // human-readable description
}
```

When an error occurs, an `Error` is thrown:

```d
throw new OutOfMemoryError("Out of memory");
```

The call stack unwinds, executing `finally` blocks, until a matching `catch` handler is found. If none is found, the default error handler displays the message and terminates the program.

## Benefits

1. **Standardized**: Consistent usage across the language and runtime library
2. **Safe defaults**: Unhandled errors produce graceful termination with a message
3. **Composable**: Old code can catch specific errors and propagate others
4. **Cannot be ignored**: Errors must be handled or the program terminates
5. **Clean code**: Normal logic is separated from error handling

## Exception Hierarchy

- `Error` - Base class for all errors (unrecoverable)
  - `Exception` - Base class for exceptions (potentially recoverable)
  - `OutOfMemoryError` - Memory allocation failure
  - `AssertError` - Assertion failure
  - `StringException` - String-related errors

## Try/Catch/Finally

```d
try
{
    // code that might throw
    auto file = new File("data.txt");
}
catch (FileException e)
{
    // handle specific error
    writeln("File error: ", e.msg);
}
catch (Exception e)
{
    // handle other exceptions
    writeln("Error: ", e.msg);
}
finally
{
    // always executed
    cleanup();
}
```

## Throwing Exceptions

```d
void divide(int a, int b)
{
    if (b == 0)
        throw new Exception("Division by zero");
    return a / b;
}
```

## Best Practices

1. Use `Exception` for recoverable errors, `Error` for unrecoverable ones
2. Catch specific exception types when possible
3. Use `finally` blocks for resource cleanup
4. Let exceptions propagate when you can't handle them locally
5. Include meaningful error messages
6. Consider `scope` guards and RAII for automatic cleanup

## No-throw Functions

Mark functions that don't throw with `nothrow`:

```d
int add(int a, int b) nothrow
{
    return a + b;  // cannot throw
}
```

This enables compiler optimizations and static checking.
