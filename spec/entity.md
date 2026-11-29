# Named Character Entities

D supports HTML 5 named character entities in string and character literals.

## Syntax

```
&Identifier;
```

## Usage

Named entities can be used in string literals and character literals (single code point entities only):

```d
char c = '&amp;';   // c is '&'
string s = "&lt;tag&gt;";  // s is "<tag>"
```

## Key Entities

| Entity | Glyph | Unicode |
|--------|-------|---------|
| `&quot;` | " | U+0022 |
| `&amp;` | & | U+0026 |
| `&lt;` | < | U+003C |
| `&gt;` | > | U+003E |
| `&apos;` | ' | U+0027 |
| `&nbsp;` | (space) | U+00A0 |
| `&copy;` | © | U+00A9 |
| `&reg;` | ® | U+00AE |
| `&trade;` | ™ | U+2122 |
| `&mdash;` | — | U+2014 |
| `&ndash;` | – | U+2013 |
| `&hellip;` | … | U+2026 |
| `&laquo;` | « | U+00AB |
| `&raquo;` | » | U+00BB |

## Notes

- Entities with multiple code points can only be used in string literals, not character literals
- The full HTML 5 named character entity list is supported
- Not all glyphs display correctly in all browsers
- These entities are primarily useful in ddoc comments and string literals
