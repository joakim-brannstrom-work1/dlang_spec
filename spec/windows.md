# Windows Programming

This covers Windows programming with 32-bit MSCOFF, 64-bit MSCOFF, console programs, GUI programs, and DLLs.

## Console Programs

A D console program is specified by having a function with D linkage at module level called `main`. When the compiler sees this, it triggers the mixin template `core.internal.entrypoint._d_cmain` to be added.

### Entry Point Template

The `_d_cmain` template looks like:

```d
template _d_cmain()
{
    extern(C)
    {
        int _d_run_main(int argc, char **argv, void* mainFunc);

        int _Dmain(char[][] args);

        int main(int argc, char **argv)
        {
            return _d_run_main(argc, argv, &_Dmain);
        }

        // Solaris, for unknown reasons, requires both a main() and an _main()
        version (Solaris)
        {
            int _main(int argc, char** argv)
            {
                return main(argc, argv);
            }
        }
    }
}
```

### Program Execution Flow

1. The `main` function in the template, because it is marked as `extern(C)`, is the entry point of a C console program.
2. The executable starts up as a C executable, with the C runtime library initialization.
3. The C runtime library runs any D functions tagged with `pragma(crt_constructor)` as part of its initialization, before it calls C `main()`. The order in which these are run is not specified.
4. The C `main` function calls the D runtime library function `_d_run_main`, passing it `argc` and `argv`, and the address of `_Dmain`.
5. The compiler renames the D `main` function in the source code to `_Dmain`.
6. `_d_run_main` initializes the D runtime library, converts `argc` and `argv` to `args`, and calls the D `main` function.
7. When the D `main` function returns, control is back in `_d_run_main` which shuts down the D runtime library.
8. Control returns to the C `main`, which returns to the C library which shuts down the C runtime library.
9. The C runtime library runs any D functions tagged with `pragma(crt_destructor)` as part of its shutdown, in the reverse order that the `pragma(crt_constructor)`s were run.
10. The program exits.

### MSCOFF Format

32-bit and 64-bit MSCOFF programs use the Microsoft Visual C/C++ compiler as the [Associated C Compiler](http://dlang.org/spec/glossary.html#acc), generate object files in the MSCOFF format, and use the Microsoft linker to link them.
