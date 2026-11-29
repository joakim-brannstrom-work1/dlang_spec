# Documentation Generator (ddoc)

D supports embedded documentation comments that are extracted and formatted into documentation pages. The goals are:

1. Readable as embedded comments
2. Easy to write with minimal tags
3. No duplication of information the compiler already knows
4. No embedded HTML
5. Based on existing D comment forms
6. Visually distinct from code

## Documentation Comment Forms

Three forms are recognized:

1. `/** ... */` - Two asterisks after opening `/`
2. `/+ ... +/` - Two plus signs after opening `/`
3. `///` - Three slashes

```d
/// One line documentation comment.

/** Multi-line documentation. */

/+ Plus-delimited documentation. +/

/**
 * Leading * is not part of the comment.
 */
```

Extra `*` and `+` on comment delimiters and left margins are ignored.

## Association with Declarations

Documentation comments are associated with the next declaration. Multiple comments for the same declaration are concatenated. Comments not associated with a declaration are ignored.

Comments preceding the `ModuleDeclaration` apply to the entire module. Comments on the same line as a declaration apply to that declaration.

## Special Sections

Special sections start with a keyword followed by a colon:

### `Example:`

Code that will be compiled and run as a test:

```d
/**
Example:
----
int x = 5;
assert(x == 5);
----
*/
```

### `Examples:`

Multiple examples:

```d
/**
Examples:
----
first example
----
----
second example
----
*/
```

### `Deprecated:`

Marks the entity as deprecated:

```d
/**
Deprecated:
    Use newFunction() instead.
*/
void oldFunction() {}
```

### `Authors:`

List of authors:

```d
/**
Authors:
    John Doe, Jane Smith
*/
```

### `Debug:`

Debug-level documentation (not included in release builds).

### `Copyright:` and `License:`

Legal information.

### `Macros:`

Define documentation macros:

```d
/**
Macros:
    $(MYMACRO hello) expands to "hello"
*/
```

## Formatting

### Headings

Use `#` for headings:

```
* # H1
* ## H2
* ### H3
* #### H4
* ##### H5
* ###### H6
```

### Inline Formatting

- `_text_` - italic
- `__text__` - bold
- `` `code` `` - inline code
- `{{code}}` - inline code (alternative)

### Code Blocks

Delimited by `----`:

```
----
code here
----
```

### Links

- `[[link text](URL)]` - external link
- `[[symbol]]` - internal link to symbol
- `[[module.symbol]]` - link to symbol in module

### Lists

- Unordered: lines starting with `-`, `*`, or `+`
- Ordered: lines starting with numbers followed by `.`

## Macros

Macros allow parameterized documentation:

```d
/**
Macros:
    $(SCALAR int)
*/
/**
Returns a $(SCALAR) value.
*/
int getValue();
```

## Escaping

Use `\(` and `\)` to escape parentheses in macro contexts.

## Command Line

Generate documentation with:
```
dmd -D yourfile.d
```

This produces `yourfile.html` by default.

## Key Principles

1. Documentation is extracted at compile time
2. Code examples in `Example:` sections are compiled and tested
3. Formatting is markdown-like but D-specific
4. Links to symbols are resolved automatically
5. Macros enable reusable documentation patterns
