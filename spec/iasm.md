# Inline Assembler

D provides an inline assembler for systems programming. The inline assembler is standardized across D implementations for the same CPU family. This document describes the x86 and x86_64 implementations.

## Basic Syntax

```d
asm pure nothrow @trusted @nogc
{
    // assembler instructions
    mov EAX, 1;
    add EBX, ECX;
}
```

Assembler instructions must be inside an `asm` block. Like functions, `asm` statements must be annotated with adequate function attributes. Attributes must be explicitly defined, they are not inferred.

**Note:** `@safe` is not allowed on asm statements (use `@trusted` instead).

## Labels

Assembler instructions can be labeled and are targets of goto statements:

```d
void *pc;
asm
{
    call L1;
  L1:
    pop  EBX;
    mov  pc[EBP], EBX;  // pc now points to code at L1
}
```

## Directives

### align
Causes the assembler to emit NOP instructions to align the next instruction on a power-of-2 boundary:
```d
align 16;  // align to 16-byte boundary
```

### even
Aligns the next instruction on an even boundary.

### naked
Causes the compiler to not generate the function prolog and epilog sequences. The entire function must be written in assembler.

### Data insertion pseudo-ops
- `db` - bytes
- `ds` - 16-bit words
- `di` - 32-bit words
- `dl` - 64-bit words
- `df` - 32-bit floats
- `dd` - 64-bit doubles
- `de` - 80-bit extended reals

```d
asm
{
    db 5, 6, 0x83;    // insert bytes
    ds 0x1234;        // insert 16-bit word
    di 0x1234;        // insert 32-bit word
    df 1.234;         // insert float
    dd 1.234;         // insert double
    db "abc";         // insert bytes for each character
}
```

## Registers

### x86 Registers
- **General purpose**: AL, AH, AX, EAX, BL, BH, BX, EBX, CL, CH, CX, ECX, DL, DH, DX, EDX
- **Pointer/Index**: BP, EBP, SP, ESP, DI, EDI, SI, ESI
- **Segment**: ES, CS, SS, DS, GS, FS
- **Control**: CR0, CR2, CR3, CR4
- **Debug**: DR0-DR3, DR6, DR7
- **Test**: TR3-TR7
- **FPU**: ST, ST(0)-ST(7)
- **MMX**: MM0-MM7
- **SSE**: XMM0-XMM7

### x86_64 Additional Registers
- **64-bit**: RAX, RBX, RCX, RDX, RBP, RSP, RDI, RSI, R8-R15
- **Byte/Word/DWORD variants**: R8B, R8W, R8D, etc.
- **Extended SSE**: XMM8-XMM15
- **AVX**: YMM0-YMM15

## Instructions

### Prefix Instructions
`lock`, `rep`, `repe`, `repne`, `repnz`, `repz` appear in their own statement:
```d
asm
{
    rep;
    nop;  // produces PAUSE instruction
}
```

### Floating Point Ops
Use the two-operand form:
```d
asm
{
    fdiv ST, ST(1);  // correct
    fmul ST, ST(0);  // correct
}
```

## Operands

Operand syntax follows Intel CPU documentation conventions: destination is left operand, source is right operand.

```d
mov EAX, 1;       // EAX = 1
add EBX, ECX;     // EBX = EBX + ECX
```

### Expression Support
Assembler expressions support:
- Arithmetic: `+`, `-`, `*`, `/`, `%`
- Bitwise: `&`, `|`, `^`, `~`, `<<`, `>>`, `>>>`
- Logical: `&&`, `||`, `!`
- Comparison: `==`, `!=`, `<`, `>`, `<=`, `>=`
- Ternary: `? :`

### Special Operands
- `$` - current instruction address
- `offsetof` - offset of a member
- `seg` - segment number of a symbol
- `this` - pointer to current object (in class methods)
- Dotted expressions - evaluated at compile time

### Type Prefixes
Disambiguate operand size when ambiguous:
```d
add byte ptr [EAX], 3;  // 8-bit
add int ptr [EAX], 7;   // 32-bit
```

Supported prefixes: `near ptr`, `far ptr`, `word ptr`, `dword ptr`, `qword ptr`, `FundamentalType ptr`

## Accessing D Variables

### Global/Local Variables
```d
int x;
asm
{
    mov EAX, x[EBP];  // access local variable
}
```

### Struct Members
```d
struct Foo { int a, b, c; }
int bar(Foo *f)
{
    asm
    {
        mov EAX, f[EBP];
        mov EBX, Foo.a[EAX];  // access member a
    }
}
```

## Common Use Cases

### Simple Computation
```d
int add(int a, int b) pure nothrow @trusted
{
    asm
    {
        mov EAX, a[EBP];
        add EAX, b[EBP];
    }
}
```

### Inline Performance-Critical Code
```d
void memset(void* ptr, byte value, size_t count) @trusted
{
    asm
    {
        mov EDI, ptr[EBP];
        mov AL, value[EBP];
        mov ECX, count[EBP];
        rep;
        stosb;
    }
}
```

## Best Practices

1. Always mark asm blocks with appropriate attributes (`@trusted`, `nothrow`, etc.)
2. Use `@trusted` instead of `@safe` for asm blocks
3. Preserve callee-saved registers if modified
4. Use `align` directive to align hot loops for better performance
5. Use type prefixes to disambiguate operand sizes
6. Be aware of calling conventions for the target platform
7. Test thoroughly - the compiler cannot verify asm correctness
