# Lexical

The lexical analysis is independent of the syntax parsing and the semantic analysis. The lexical analyzer splits the source text into tokens using the maximal munch algorithm (longest possible token).

## Source File Structure

```bnf
SourceFile:
    ByteOrderMark Moduleopt
    Shebang Moduleopt
    Moduleopt
```

## Encoding

Source text can be encoded as:
- ASCII (7-bit)
- UTF-8
- UTF-16BE/LE
- UTF-32BE/LE

UTF Byte Order Marks:

| Format | BOM |
|--------|-----|
| UTF-8 | EF BB BF |
| UTF-16BE | FE FF |
| UTF-16LE | FF FE |
| UTF-32BE | 00 00 FE FF |
| UTF-32LE | FF FE 00 00 |
| ASCII | no BOM |

If no BOM is present, the first character must be ≤ U+0000007F.

## Tokenization

The source text is decoded into Unicode *Character*s and divided into: *WhiteSpace*, *EndOfLine*, *Comment*, *SpecialTokenSequence*, and *Token*.

### Maximal Munch Exceptions

- `..` between two floating point literals (e.g., `1..2`) is interpreted as if separated by a space from the first integer
- `1.a` is interpreted as three tokens `1`, `.`, `a`, whereas `1. a` is two tokens `1.` and `a`

## Comments

```bnf
Comment:
    BlockComment
    LineComment
    NestingBlockComment

BlockComment:
    /* Charactersopt */

LineComment:
    // Charactersopt EndOfLine

NestingBlockComment:
    /+ NestingBlockCommentCharactersopt +/
```

Three kinds of comments:
1. **Block comments** - span multiple lines, do not nest
2. **Line comments** - terminate at end of line
3. **Nesting block comments** - span multiple lines and can nest

Comments cannot be used as token concatenators. `abc/**/def` is two tokens `abc` and `def`, not one `abcdef` token.

## Identifiers

```bnf
Identifier:
    IdentifierStart
    IdentifierStart IdentifierChars

IdentifierStart:
    _
    Letter
    UniversalAlpha

IdentifierChar:
    IdentifierStart
    0-9
```

Identifiers start with a letter, `_`, or universal alpha, followed by letters, `_`, digits, or universal alphas. Identifiers are case-sensitive and can be arbitrarily long.

**Implementation Defined:** Identifiers starting with `__` (two underscores) are reserved.

## String Literals

```bnf
StringLiteral:
    WysiwygString
    AlternateWysiwygString
    DoubleQuotedString
    DelimitedString
    TokenString
    HexString
```

In all string literal forms, an *EndOfLine* is regarded as a single `\n` character.

### Wysiwyg Strings

```bnf
WysiwygString:
    r" WysiwygCharactersopt " StringPostfixopt

AlternateWysiwygString:
    ` WysiwygCharactersopt ` StringPostfixopt
```

No escape sequences inside wysiwyg strings:

```d
r"I am Oz"
r"c:\games\Sudoku.exe"
r"ab\n"  // string is 4 characters: 'a', 'b', '\', 'n'

`the Great and Powerful.`
`c:\games\Empire.exe`
```

### Double Quoted Strings

```bnf
DoubleQuotedString:
    " DoubleQuotedCharactersopt " StringPostfixopt
```

Escape sequences can be embedded:

```d
"Who are you?"
"c:\\games\\Doom.exe"
"ab\n"   // string is 3 characters: 'a', 'b', and a linefeed
```

### Delimited Strings

```bnf
DelimitedString:
    q" Delimiter WysiwygCharactersopt MatchingDelimiter " StringPostfixopt
    q"( ParenDelimitedCharactersopt )" StringPostfixopt
    q"[ BracketDelimitedCharactersopt ]" StringPostfixopt
    q"{ BraceDelimitedCharactersopt }" StringPostfixopt
    q"< AngleDelimitedCharactersopt >" StringPostfixopt
```

Nesting delimiters:

| Delimiter | Matching Delimiter |
|-----------|-------------------|
| `[` | `]` |
| `(` | `)` |
| `<` | `>` |
| `{` | `}` |

```d
q"(foo(xxx))"   // "foo(xxx)"
q"[foo{]"       // "foo{"
```

Identifier delimiters (heredoc style):

```d
writeln(q"EOS
This
is a multi-line
heredoc string
EOS"
);
```

The newline following the opening identifier is not part of the string. The closing identifier must be on its own line at the leftmost column.

### Token Strings

```bnf
TokenString:
    q{ TokenStringTokensopt } StringPostfixopt
```

Token strings open with `q{` and close with `}`. Must contain valid D tokens. Braces nest:

```d
q{this is the voice of}   // "this is the voice of"
q{/*}*/ }                 // "/*}*/ "
q{ world(q{control}); }   // " world(q{control}); "
```

### Hex Strings

```bnf
HexString:
    x" HexStringCharsopt " StringPostfixopt
```

Hex strings allow string literals using hex data:

```d
x"0A"              // same as "\x0A"
x"00 FBCD 32FD 0A" // same as "\x00\xFB\xCD\x32\xFD\x0A"
```
