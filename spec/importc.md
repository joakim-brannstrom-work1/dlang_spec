# ImportC

ImportC is a C compiler embedded into the D implementation. It enables direct importation of C files without needing to manually prepare a D file corresponding to the declarations in the C file. It directly compiles C files into modules that can be linked with D code.

## Overview

- ImportC implements ISO/IEC 9899:2011 (C11)
- Can compile and link 100% C programs
- C files are compiled into D modules
- Adjustments are made to match the Associated C Compiler behavior

**Note:** ImportC is different from BetterC. ImportC is an actual C compiler. BetterC is a subset of D that relies only on the C Standard library.

## Usage

### Command Line

```bash
dmd hello.c
./hello
```

File extensions: `.i` (tried first), `.c`

### Importing from D

```d
import std.stdio;
import functions;  // if functions.c exists, ImportC compiles it

void main()
{
    writefln("The square of %s is %s", 7, square(7));
}
```

Compile:
```bash
dmd demo.d functions.c
```

## Preprocessing

ImportC does not have a preprocessor. It compiles C files after they have been run through the C preprocessor.

### Automatic Preprocessing

For `.c` files, ImportC runs the preprocessor automatically:

- Windows with `-m32omf`: uses `sppn.exe`
- Windows with `-m32mscoff` or `-m64`: uses `cl.exe /P /Zc:preprocessor`
- OSX: uses `clang -E`
- Other: uses `cpp`

### Manual Preprocessing

Use `-Ppreprocessorflag` to pass flags to the preprocessor.
Use `-v` to observe the preprocessor command.

### importc.h

The druntime file `src/importc.h` is automatically `#include`d first. It provides adjustments for C compiler extensions not supported by ImportC.

## Supported Features

ImportC supports standard C11 features including:

- All C11 types and operators
- Functions and function pointers
- Structs and unions
- Enums
- Arrays and pointers
- Control flow (if, switch, for, while, do-while)
- Preprocessor directives (after preprocessing)
- Inline assembly (platform-specific)

## Limitations

- C99, C89, and K+R C are not supported
- Some C compiler extensions may not be supported
- POSIX systems: older GCC preprocessors (pre-2008) may have issues with `-Wno-builtin-macro-redefined`

## Interfacing with D

### Calling C from D

```d
// In D code
import mycmodule;  // mycmodule.c is compiled by ImportC

void main() {
    mycfunction();  // call C function
}
```

### Calling D from C

Mark D functions with `extern(C)`:

```d
extern(C) void myDFunction() {
    // D code
}
```

## Best Practices

1. Use `.c` extension for files that need preprocessing
2. Use `.i` extension for preprocessed files
3. Explicitly specify file extensions on command line
4. Use `extern(C)` linkage for D functions called from C
5. Include `importc.h` adjustments for C compiler extensions
6. Test with the target platform's C compiler compatibility

## Example: Mixed D/C Program

C file (`functions.c`):
```c
int square(int i)
{
    return i * i;
}
```

D file (`demo.d`):
```d
import std.stdio;
import functions;

void main()
{
    int i = 7;
    writefln("The square of %s is %s", i, square(i));
}
```

Compile and run:
```bash
dmd demo.d functions.c
./demo
# Output: The square of 7 is 49
```
