# Interpolation Expression Sequence

Interpolation Expression Sequences (IES) are expressions that intersperse string literal data and values. An interpolation expression is written like a string, but can contain values that are passed directly to a function that is able to accept them. It is transformed into a *Sequence* of expressions that can be overloaded or handled by template functions.

```bnf
InterpolationExpressionSequence:
    InterpolatedDoubleQuotedLiteral
    InterpolatedWysiwygLiteral
    InterpolatedTokenLiteral
```

An Interpolation Expression sequence can be either wysiwyg quoted, double quoted, or a token literal. Only double quoted literals can have escapes in them.

Unlike string literals, IES literals cannot have a suffix defining the width of the character type for the string expressions.

## Double Quoted IES

```bnf
InterpolatedDoubleQuotedLiteral:
    i" InterpolatedDoubleQuotedCharactersopt "

InterpolatedDoubleQuotedCharacter:
    DoubleQuotedCharacter
    InterpolationEscapeSequence
    InterpolationExpression

InterpolationEscapeSequence:
    EscapeSequence
    \$

InterpolationExpression:
    $( AssignExpression )
```

Like *DoubleQuotedString* strings, double-quoted IES literals can have escape characters in them. Added to the normal escapes is the ability to escape a literal `$`.

A `$` followed by any character other than a left parenthesis is treated as a literal `$` in the expression, there is no need to escape it.

The expression inside an *InterpolationExpression* is a full D expression, and escapes are not needed inside that part of the expression.

## Wysiwyg IES

```bnf
InterpolatedWysiwygLiteral:
    i` InterpolatedWysiwygCharactersopt `

InterpolatedWysiwygCharacter:
    WysiwygCharacter
    InterpolationExpression
```

Wysiwyg ("what you see is what you get") IES literals are defined like *WysiwygString* strings, but only support backquote syntax. No escapes are recognized inside these literals.

## Token IES

```bnf
InterpolatedTokenLiteral:
    iq{ InterpolatedTokenStringTokensopt }

InterpolatedTokenStringToken:
    InterpolatedTokenNoBraces
    { InterpolatedTokenStringTokensopt }

InterpolatedTokenNoBraces:
    TokenNoBraces
    InterpolationExpression
```

Like *TokenString*, IES Token literals must contain only valid D tokens, with the exception of *InterpolationExpression*. No escapes are recognized.
