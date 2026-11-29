# D Grammar


After the [lexical analyzer](../spec/lex.html) has created tokens from
the source text, the tokens are parsed into the following key
constructs:

- A [*Module*](../spec/module.html#Module) normally has
  [*DeclDef*](../spec/module.html#DeclDef)s.
- *DeclDef* can be a
  [*Declaration*](../spec/declaration.html#Declaration).
- *Declaration* includes:
  - [*VarDeclarations*](../spec/declaration.html#VarDeclarations), which
    declares one or more variables with a
    [*Type*](../spec/type.html#Type)
  - [*FuncDeclaration*](../spec/function.html#FuncDeclaration), which
    can have a [*BlockStatement*](../spec/statement.html#BlockStatement)
- *BlockStatement* can have
  [*Statement*](../spec/statement.html#Statement)s.
- *Statement* includes:
  - *BlockStatement*
  - [*DeclarationStatement*](../spec/statement.html#DeclarationStatement),
    which has a *Declaration*
  - [*ExpressionStatement*](../spec/statement.html#ExpressionStatement),
    which has an [*Expression*](../spec/expression.html#Expression)

::: {.spec-boxes .note}
**Note:** The remainder of this page is auto-generated, see the other
pages for semantic details.
:::


``` {.bnf .notranslate}
Module:
    ModuleDeclaration
    ModuleDeclaration DeclDefs
    DeclDefs

DeclDefs:
    DeclDef
    DeclDef DeclDefs

DeclDef:
    AttributeSpecifier
    Declaration
    Constructor
    Destructor
    Postblit
    Invariant
    UnitTest
    AliasThis
    StaticConstructor
    StaticDestructor
    SharedStaticConstructor
    SharedStaticDestructor
    ConditionalDeclaration
    DebugSpecification
    VersionSpecification
    MixinDeclaration
    EmptyDeclaration

EmptyDeclaration:
    ;
```

``` {.bnf .notranslate}
ModuleDeclaration:
    ModuleAttributesopt module ModuleFullyQualifiedName ;

ModuleAttributes:
    ModuleAttribute
    ModuleAttribute ModuleAttributes

ModuleAttribute:
    DeprecatedAttribute
    UserDefinedAttribute

ModuleFullyQualifiedName:
    ModuleName
    Packages . ModuleName

ModuleName:
    Identifier
```

``` {.bnf .notranslate}
Packages:
    PackageName
    Packages . PackageName

PackageName:
    Identifier
```

``` {.bnf .notranslate}
ImportDeclaration:
    import ImportList ;
    static import ImportList ;

ImportList:
    Import
    ImportBindings
    Import , ImportList

Import:
    ModuleFullyQualifiedName
    ModuleAliasIdentifier = ModuleFullyQualifiedName

ImportBindings:
    Import : ImportBindList

ImportBindList:
    ImportBind
    ImportBind , ImportBindList

ImportBind:
    Identifier
    Identifier = Identifier

ModuleAliasIdentifier:
    Identifier
```

``` {.bnf .notranslate}
MixinDeclaration:
    mixin ( ArgumentList ) ;
```


``` {.bnf .notranslate}
Declaration:
    FuncDeclaration
    VarDeclarations
    AliasDeclaration
    AliasAssign
    AggregateDeclaration
    EnumDeclaration
    ImportDeclaration
    ConditionalDeclaration
    StaticForeachDeclaration
    StaticAssert
    TemplateDeclaration
    TemplateMixinDeclaration
    TemplateMixin
```

``` {.bnf .notranslate}
AggregateDeclaration:
    ClassDeclaration
    InterfaceDeclaration
    StructDeclaration
    UnionDeclaration
```

``` {.bnf .notranslate}
VarDeclarations:
    StorageClassesopt BasicType TypeSuffixesopt IdentifierInitializers ;
    AutoDeclaration

IdentifierInitializers: 
    IdentifierInitializer
    IdentifierInitializer , IdentifierInitializers

IdentifierInitializer: 
    Identifier
    Identifier TemplateParametersopt = Initializer

Declarator: 
    TypeSuffixesopt Identifier
```

``` {.bnf .notranslate}
StorageClasses:
    StorageClass
    StorageClass StorageClasses

StorageClass:
    LinkageAttribute
    AlignAttribute
    AtAttribute
    deprecated
    enum
    static
    extern
    abstract
    final
    override
    synchronized
    auto
    scope
    const
    immutable
    inout
    shared
    __gshared
    Property
    nothrow
    pure
    ref
```

``` {.bnf .notranslate}
Initializer:
    VoidInitializer
    NonVoidInitializer

NonVoidInitializer:
    ArrayInitializer
    StructInitializer
    AssignExpression
```

``` {.bnf .notranslate}
VoidInitializer:
    void
```

``` {.bnf .notranslate}
AutoDeclaration:
    StorageClasses AutoAssignments ;

AutoAssignments:
    AutoAssignment
    AutoAssignments , AutoAssignment

AutoAssignment:
    Identifier TemplateParametersopt = Initializer
```

``` {.bnf .notranslate}
AliasDeclaration:
    alias StorageClassesopt BasicType TypeSuffixesopt Identifiers ;
    alias StorageClassesopt BasicType FuncDeclarator ;
    alias AliasAssignments ;

Identifiers:
    Identifier
    Identifier , Identifiers

AliasAssignments:
    AliasAssignment
    AliasAssignments , AliasAssignment

AliasAssignment:
    Identifier TemplateParametersopt = StorageClassesopt Type
    Identifier TemplateParametersopt = FunctionLiteral
    Identifier TemplateParametersopt = StorageClassesopt Type Parameters MemberFunctionAttributesopt
```

``` {.bnf .notranslate}
AliasAssign:
    Identifier = Type
```

``` {.bnf .notranslate}
AliasReassignment:
    Identifier = StorageClassesopt Type
    Identifier = FunctionLiteral
    Identifier = StorageClassesopt BasicType Parameters MemberFunctionAttributesopt
```


``` {.bnf .notranslate}
Type:
    TypeCtorsopt BasicType TypeSuffixesopt

TypeCtors:
    TypeCtor
    TypeCtor TypeCtors

TypeCtor:
    const
    immutable
    inout
    shared

BasicType:
    FundamentalType
    . QualifiedIdentifier
    QualifiedIdentifier
    Typeof
    Typeof . QualifiedIdentifier
    TypeCtor ( Type )
    Vector
    TraitsExpression
    MixinType

Vector:
    __vector ( VectorBaseType )

VectorBaseType:
    Type

FundamentalType:
    bool
    byte
    ubyte
    short
    ushort
    int
    uint
    long
    ulong
    cent
    ucent
    char
    wchar
    dchar
    float
    double
    real
    ifloat
    idouble
    ireal
    cfloat
    cdouble
    creal
    void

TypeSuffixes:
    TypeSuffix TypeSuffixesopt

TypeSuffix:
    *
    [ ]
    [ AssignExpression ]
    [ AssignExpression .. AssignExpression ]
    [ Type ]
    delegate Parameters MemberFunctionAttributesopt
    function Parameters FunctionAttributesopt

QualifiedIdentifier:
    Identifier
    Identifier . QualifiedIdentifier
    TemplateInstance
    TemplateInstance . QualifiedIdentifier
    Identifier [ AssignExpression ]
    Identifier [ AssignExpression ] . QualifiedIdentifier
```

``` {.bnf .notranslate}
Typeof:
    typeof ( Expression )
    typeof ( return )
```

``` {.bnf .notranslate}
MixinType:
    mixin ( ArgumentList )
```


``` {.bnf .notranslate}
AttributeSpecifier:
    Attribute :
    Attribute DeclarationBlock

Attribute:
    AlignAttribute
    AtAttribute
    DeprecatedAttribute
    FunctionAttributeKwd
    LinkageAttribute
    Pragma
    VisibilityAttribute
    abstract
    auto
    const
    final
    __gshared
    extern
    immutable
    inout
    override
    ref
    return
    scope
    shared
    static
    synchronized

FunctionAttributeKwd:
    nothrow
    pure

AtAttribute:
    @ disable
    @ __future
    @ nogc
    @ live
    Property
    @ safe
    @ system
    @ trusted
    UserDefinedAttribute

Property:
    @ property

DeclarationBlock:
    DeclDef
    { DeclDefsopt }
```

``` {.bnf .notranslate}
LinkageAttribute:
    extern ( LinkageType )
    extern ( C ++ , )
    extern ( C ++ , QualifiedIdentifier )
    extern ( C ++ , NamespaceList )
    extern ( C ++ , class )
    extern ( C ++ , struct )

LinkageType:
    C
    C ++
    D
    Windows
    System
    Objective - C

NamespaceList:
    ConditionalExpression
    ConditionalExpression ,
    ConditionalExpression , NamespaceList
```

``` {.bnf .notranslate}
AlignAttribute:
    align ( default )
    align
    align ( AssignExpression )
```

``` {.bnf .notranslate}
DeprecatedAttribute:
    deprecated
    deprecated ( AssignExpression )
```

``` {.bnf .notranslate}
VisibilityAttribute:
    export
    package
    package ( QualifiedIdentifier )
    private
    protected
    public
```

``` {.bnf .notranslate}
UserDefinedAttribute:
    @ ( TemplateArgumentList )
    @ TemplateSingleArgument
    @ Identifier ( NamedArgumentListopt )
    @ TemplateInstance
    @ TemplateInstance ( NamedArgumentListopt )
```


``` {.bnf .notranslate}
PragmaDeclaration:
    Pragma ;
    Pragma DeclarationBlock

PragmaStatement:
    Pragma ;
    Pragma NoScopeStatement

Pragma:
    pragma ( Identifier )
    pragma ( Identifier , ArgumentList )
```


``` {.bnf .notranslate}
Expression:
    CommaExpression
```

``` {.bnf .notranslate}
CommaExpression:
    AssignExpression
    CommaExpression , AssignExpression
```

``` {.bnf .notranslate}
AssignExpression:
    ConditionalExpression
    ConditionalExpression = AssignExpression
    ConditionalExpression += AssignExpression
    ConditionalExpression -= AssignExpression
    ConditionalExpression *= AssignExpression
    ConditionalExpression /= AssignExpression
    ConditionalExpression %= AssignExpression
    ConditionalExpression &= AssignExpression
    ConditionalExpression |= AssignExpression
    ConditionalExpression ^= AssignExpression
    ConditionalExpression ~= AssignExpression
    ConditionalExpression <<= AssignExpression
    ConditionalExpression >>= AssignExpression
    ConditionalExpression >>>= AssignExpression
    ConditionalExpression ^^= AssignExpression
```

``` {.bnf .notranslate}
ConditionalExpression:
    OrOrExpression
    OrOrExpression ? Expression : ConditionalExpression
```

``` {.bnf .notranslate}
OrOrExpression:
    AndAndExpression
    OrOrExpression || AndAndExpression
```

``` {.bnf .notranslate}
AndAndExpression:
    OrExpression
    AndAndExpression && OrExpression
```

``` {.bnf .notranslate}
OrExpression:
    XorExpression
    OrExpression | XorExpression
```

``` {.bnf .notranslate}
XorExpression:
    AndExpression
    XorExpression ^ AndExpression
```

``` {.bnf .notranslate}
AndExpression:
    CmpExpression
    AndExpression & CmpExpression
```

``` {.bnf .notranslate}
CmpExpression:
    EqualExpression
    IdentityExpression
    RelExpression
    InExpression
    ShiftExpression
```

``` {.bnf .notranslate}
EqualExpression:
    ShiftExpression == ShiftExpression
    ShiftExpression != ShiftExpression
```

``` {.bnf .notranslate}
IdentityExpression:
    ShiftExpression is ShiftExpression
    ShiftExpression ! is ShiftExpression
```

``` {.bnf .notranslate}
RelExpression:
    ShiftExpression < ShiftExpression
    ShiftExpression <= ShiftExpression
    ShiftExpression > ShiftExpression
    ShiftExpression >= ShiftExpression
```

``` {.bnf .notranslate}
InExpression:
    ShiftExpression in ShiftExpression
    ShiftExpression ! in ShiftExpression
```

``` {.bnf .notranslate}
ShiftExpression:
    AddExpression
    ShiftExpression << AddExpression
    ShiftExpression >> AddExpression
    ShiftExpression >>> AddExpression
```

``` {.bnf .notranslate}
AddExpression:
    MulExpression
    AddExpression + MulExpression
    AddExpression - MulExpression
    AddExpression ~ MulExpression
```

``` {.bnf .notranslate}
MulExpression:
    UnaryExpression
    MulExpression * UnaryExpression
    MulExpression / UnaryExpression
    MulExpression % UnaryExpression
```

``` {.bnf .notranslate}
UnaryExpression:
    & UnaryExpression
    ++ UnaryExpression
    -- UnaryExpression
    * UnaryExpression
    - UnaryExpression
    + UnaryExpression
    ! UnaryExpression
    ComplementExpression
    DeleteExpression
    CastExpression
    ThrowExpression
    PowExpression
```

``` {.bnf .notranslate}
ComplementExpression:
    ~ UnaryExpression
```

``` {.bnf .notranslate}
DeleteExpression:
    delete UnaryExpression
```

``` {.bnf .notranslate}
CastExpression:
    cast ( Type ) UnaryExpression
    CastQual
```

``` {.bnf .notranslate}
CastQual:
    cast ( TypeCtorsopt ) UnaryExpression
```

``` {.bnf .notranslate}
ThrowExpression:
    throw AssignExpression
```

``` {.bnf .notranslate}
PowExpression:
    PostfixExpression
    PostfixExpression ^^ UnaryExpression
```

``` {.bnf .notranslate}
PostfixExpression:
    PrimaryExpression
    PostfixExpression . Identifier
    PostfixExpression . TemplateInstance
    PostfixExpression . NewExpression
    PostfixExpression ++
    PostfixExpression --
    PostfixExpression ( NamedArgumentListopt )
    TypeCtorsopt BasicType ( NamedArgumentListopt )
    PostfixExpression IndexOperation
    PostfixExpression SliceOperation
```

``` {.bnf .notranslate}
ArgumentList:
    AssignExpression
    AssignExpression ,
    AssignExpression , ArgumentList

NamedArgumentList:
    NamedArgument
    NamedArgument ,
    NamedArgument , NamedArgumentList

NamedArgument:
    Identifier : AssignExpression
    AssignExpression
```

``` {.bnf .notranslate}
IndexOperation:
    [ ArgumentList ]
```

``` {.bnf .notranslate}
SliceOperation:
    [ ]
    [ Slice ]
    [ Slice , ]

Slice:
    AssignExpression
    AssignExpression , Slice
    AssignExpression .. AssignExpression
    AssignExpression .. AssignExpression , Slice
```

``` {.bnf .notranslate}
PrimaryExpression:
    Identifier
    . Identifier
    TemplateInstance
    . TemplateInstance
    $
    LiteralExpression
    AssertExpression
    MixinExpression
    ImportExpression
    NewExpression
    FundamentalType . Identifier
    TypeCtoropt ( Type ) . Identifier
    ( Type ) . TemplateInstance
    FundamentalType ( NamedArgumentListopt )
    TypeCtoropt ( Type ) ( NamedArgumentListopt )
    Typeof
    TypeidExpression
    IsExpression
    ( Expression )
    SpecialKeyword
    RvalueExpression
    TraitsExpression

LiteralExpression:
    this
    super
    null
    true
    false
    IntegerLiteral
    FloatLiteral
    CharacterLiteral
    StringLiteral
    InterpolationExpressionSequence
    ArrayLiteral
    AssocArrayLiteral
    FunctionLiteral
```

``` {.bnf .notranslate}
ArrayLiteral:
    [ ArgumentListopt ]
```

``` {.bnf .notranslate}
AssocArrayLiteral:
    [ KeyValuePairs ]

KeyValuePairs:
    KeyValuePair
    KeyValuePair , KeyValuePairs

KeyValuePair:
    KeyExpression : ValueExpression

KeyExpression:
    AssignExpression

ValueExpression:
    AssignExpression
```

``` {.bnf .notranslate}
FunctionLiteral:
    function RefOrAutoRefopt BasicTypeWithSuffixesopt ParameterWithAttributesopt FunctionLiteralBody
    delegate RefOrAutoRefopt BasicTypeWithSuffixesopt ParameterWithMemberAttributesopt FunctionLiteralBody
    RefOrAutoRefopt ParameterWithMemberAttributes FunctionLiteralBody
    BlockStatement
    Identifier => AssignExpression

BasicTypeWithSuffixes:
    BasicType TypeSuffixesopt

ParameterWithAttributes:
    Parameters FunctionAttributesopt

ParameterWithMemberAttributes:
    Parameters MemberFunctionAttributesopt

FunctionLiteralBody:
    => AssignExpression
    SpecifiedFunctionBody

RefOrAutoRef:
    ref
    auto ref
```

``` {.bnf .notranslate}
AssertExpression:
    assert ( AssertArguments )

AssertArguments:
    AssignExpression
    AssignExpression ,
    AssignExpression , AssignExpression
    AssignExpression , AssignExpression ,
```

``` {.bnf .notranslate}
MixinExpression:
    mixin ( ArgumentList )
```

``` {.bnf .notranslate}
ImportExpression:
    import ( AssignExpression )
```

``` {.bnf .notranslate}
NewExpression:
    new Type
    new Type [ AssignExpression ]
    new Type ( NamedArgumentListopt )
    NewAnonClassExpression
```

``` {.bnf .notranslate}
TypeidExpression:
    typeid ( Type )
    typeid ( Expression )
```

``` {.bnf .notranslate}
IsExpression:
    is ( Type )
    is ( Type : TypeSpecialization )
    is ( Type == TypeSpecialization )
    is ( Type : TypeSpecialization , TemplateParameterList )
    is ( Type == TypeSpecialization , TemplateParameterList )
    is ( Type Identifier )
    is ( Type Identifier : TypeSpecialization )
    is ( Type Identifier == TypeSpecialization )
    is ( Type Identifier : TypeSpecialization , TemplateParameterList )
    is ( Type Identifier == TypeSpecialization , TemplateParameterList )


TypeSpecialization:
    Type
    TypeCtor
    struct
    union
    class
    interface
    enum
    __vector
    function
    delegate
    super
    return
    __parameters
    module
    package
```

``` {.bnf .notranslate}
RvalueExpression:
    __rvalue ( AssignExpression )
```

``` {.bnf .notranslate}
SpecialKeyword:
    __FILE__
    __FILE_FULL_PATH__
    __MODULE__
    __LINE__
    __FUNCTION__
    __PRETTY_FUNCTION__
```


``` {.bnf .notranslate}
Statement:
    EmptyStatement
    NonEmptyStatement
    ScopeBlockStatement

EmptyStatement:
    ;

NoScopeNonEmptyStatement:
    NonEmptyStatement
    BlockStatement

NoScopeStatement:
    EmptyStatement
    NonEmptyStatement
    BlockStatement

NonEmptyOrScopeBlockStatement:
    NonEmptyStatement
    ScopeBlockStatement

NonEmptyStatement:
    NonEmptyStatementNoCaseNoDefault
    CaseStatement
    CaseRangeStatement
    DefaultStatement

NonEmptyStatementNoCaseNoDefault:
    LabeledStatement
    ExpressionStatement
    DeclarationStatement
    IfStatement
    WhileStatement
    DoStatement
    ForStatement
    ForeachStatement
    SwitchStatement
    FinalSwitchStatement
    ContinueStatement
    BreakStatement
    ReturnStatement
    GotoStatement
    WithStatement
    SynchronizedStatement
    TryStatement
    ScopeGuardStatement
    AsmStatement
    MixinStatement
    ForeachRangeStatement
    PragmaStatement
    ConditionalStatement
    StaticForeachStatement
    ImportDeclaration
```

``` {.bnf .notranslate}
ScopeStatement:
    NonEmptyStatement
    BlockStatement
```

``` {.bnf .notranslate}
ScopeBlockStatement:
    BlockStatement
```

``` {.bnf .notranslate}
LabeledStatement:
    Identifier :
    Identifier : Statement
```

``` {.bnf .notranslate}
BlockStatement:
    { }
    { StatementList }

StatementList:
    Statement
    Statement StatementList
```

``` {.bnf .notranslate}
ExpressionStatement:
    Expression ;
```

``` {.bnf .notranslate}
DeclarationStatement:
    StorageClassesopt Declaration
```

``` {.bnf .notranslate}
IfStatement:
    if ( IfCondition ) ThenStatement
    if ( IfCondition ) ThenStatement else ElseStatement

IfCondition:
    Expression
    IfConditionStorageClasses Identifier = Expression
    IfConditionStorageClassesopt BasicType Declarator = Expression

IfConditionStorageClasses:
    IfConditionStorageClass
    IfConditionStorageClass IfConditionStorageClasses

IfConditionStorageClass:
    scope
    auto
    ref
    TypeCtor

ThenStatement:
    ScopeStatement

ElseStatement:
    ScopeStatement
```

``` {.bnf .notranslate}
WhileStatement:
    while ( IfCondition ) ScopeStatement
```

``` {.bnf .notranslate}
DoStatement:
    do ScopeStatement  while ( Expression ) ;
```

``` {.bnf .notranslate}
ForStatement:
    for ( Initialize Testopt ; Incrementopt ) ScopeStatement

Initialize:
    ;
    NoScopeNonEmptyStatement

Test:
    Expression

Increment:
    Expression
```

``` {.bnf .notranslate}
AggregateForeach:
    Foreach ( ForeachTypeList ; ForeachAggregate )

ForeachStatement:
    AggregateForeach NoScopeNonEmptyStatement

Foreach:
    foreach
    foreach_reverse

ForeachTypeList:
    ForeachType
    ForeachType , ForeachTypeList

ForeachType:
    ForeachTypeAttributesopt BasicType Declarator
    ForeachTypeAttributesopt Identifier
    ForeachTypeAttributesopt alias Identifier

ForeachTypeAttributes:
    ForeachTypeAttribute
    ForeachTypeAttribute ForeachTypeAttributes

ForeachTypeAttribute:
    enum
    ref
    scope
    TypeCtor

ForeachAggregate:
    Expression
```

``` {.bnf .notranslate}
OpApplyDeclaration:
    int opApply ( scope int delegate ( OpApplyParameters ) dg ) ;

OpApplyParameters:
    OpApplyParameter
    OpApplyParameter, OpApplyParameters

OpApplyParameter:
    ForeachTypeAttributesopt BasicType Declarator
```

``` {.bnf .notranslate}
RangeForeach:
    Foreach ( ForeachType ; LwrExpression .. UprExpression )

LwrExpression:
    Expression

UprExpression:
    Expression

ForeachRangeStatement:
    RangeForeach ScopeStatement
```

``` {.bnf .notranslate}
SwitchStatement:
    switch ( IfCondition ) ScopeStatement

CaseStatement:
    case ArgumentList : ScopeStatementListopt

DefaultStatement:
    default : ScopeStatementListopt

ScopeStatementList:
    StatementListNoCaseNoDefault

StatementListNoCaseNoDefault:
    StatementNoCaseNoDefault
    StatementNoCaseNoDefault StatementListNoCaseNoDefault

StatementNoCaseNoDefault:
    EmptyStatement
    NonEmptyStatementNoCaseNoDefault
    ScopeBlockStatement
```

``` {.bnf .notranslate}
CaseRangeStatement:
    case FirstExp : .. case LastExp : ScopeStatementListopt

FirstExp:
    AssignExpression

LastExp:
    AssignExpression
```

``` {.bnf .notranslate}
FinalSwitchStatement:
    final switch ( IfCondition ) ScopeStatement
```

``` {.bnf .notranslate}
ContinueStatement:
    continue Identifieropt ;
```

``` {.bnf .notranslate}
BreakStatement:
    break Identifieropt ;
```

``` {.bnf .notranslate}
ReturnStatement:
    return Expressionopt ;
```

``` {.bnf .notranslate}
GotoStatement:
    goto Identifier ;
    goto default ;
    goto case ;
    goto case Expression ;
```

``` {.bnf .notranslate}
WithStatement:
    with ( Expression ) ScopeStatement
    with ( Symbol ) ScopeStatement
    with ( TemplateInstance ) ScopeStatement
```

``` {.bnf .notranslate}
SynchronizedStatement:
    synchronized ScopeStatement
    synchronized ( Expression ) ScopeStatement
```

``` {.bnf .notranslate}
TryStatement:
    try ScopeStatement Catches
    try ScopeStatement Catches FinallyStatement
    try ScopeStatement FinallyStatement

Catches:
    Catch
    Catch Catches

Catch:
    catch ( CatchParameter ) NoScopeNonEmptyStatement

CatchParameter:
    BasicType Identifieropt

FinallyStatement:
    finally NoScopeNonEmptyStatement
```

``` {.bnf .notranslate}
ScopeGuardStatement:
    scope ( exit ) NonEmptyOrScopeBlockStatement
    scope ( success ) NonEmptyOrScopeBlockStatement
    scope ( failure ) NonEmptyOrScopeBlockStatement
```

``` {.bnf .notranslate}
AsmStatement:
    asm FunctionAttributesopt { AsmInstructionListopt }

AsmInstructionList:
    AsmInstruction ;
    AsmInstruction ; AsmInstructionList
```

``` {.bnf .notranslate}
MixinStatement:
    mixin ( ArgumentList ) ;
```


``` {.bnf .notranslate}
ArrayInitializer:
    [ ArrayElementInitializersopt ]

ArrayElementInitializers:
    ArrayElementInitializer
    ArrayElementInitializer ,
    ArrayElementInitializer , ArrayElementInitializers

ArrayElementInitializer:
    NonVoidInitializer
    AssignExpression : NonVoidInitializer
```


``` {.bnf .notranslate}
StructDeclaration:
    struct Identifier ;
    struct Identifier AggregateBody
    StructTemplateDeclaration
    AnonStructDeclaration

AnonStructDeclaration:
    struct AggregateBody
```

``` {.bnf .notranslate}
UnionDeclaration:
    union Identifier ;
    union Identifier AggregateBody
    UnionTemplateDeclaration
    AnonUnionDeclaration

AnonUnionDeclaration:
    union AggregateBody
```

``` {.bnf .notranslate}
AggregateBody:
    { DeclDefsopt }
```

``` {.bnf .notranslate}
StructInitializer:
    { StructMemberInitializersopt }

StructMemberInitializers:
    StructMemberInitializer
    StructMemberInitializer ,
    StructMemberInitializer , StructMemberInitializers

StructMemberInitializer:
    NonVoidInitializer
    Identifier : NonVoidInitializer
```

``` {.bnf .notranslate}
Postblit:
    this ( this ) MemberFunctionAttributesopt FunctionBody
    this ( this ) MemberFunctionAttributesopt MissingFunctionBody
```

``` {.bnf .notranslate}
Invariant:
    invariant ( ) BlockStatement
    invariant BlockStatement
    invariant ( AssertArguments ) ;
```

``` {.bnf .notranslate}
AliasThis:
    alias Identifier this ;
    alias this = Identifier ;
```


``` {.bnf .notranslate}
ClassDeclaration:
    class Identifier ;
    class Identifier BaseClassListopt AggregateBody
    ClassTemplateDeclaration

BaseClassList:
    : SuperClassOrInterface
    : SuperClassOrInterface , Interfaces

SuperClassOrInterface:
    BasicType

Interfaces:
    Interface
    Interface , Interfaces

Interface:
    BasicType
```

``` {.bnf .notranslate}
Constructor:
    this Parameters MemberFunctionAttributesopt FunctionBody
    this Parameters MemberFunctionAttributesopt MissingFunctionBody
    ConstructorTemplate
```

``` {.bnf .notranslate}
Destructor:
    ~ this ( ) MemberFunctionAttributesopt FunctionBody
    ~ this ( ) MemberFunctionAttributesopt MissingFunctionBody
```

``` {.bnf .notranslate}
StaticConstructor:
    static this ( ) MemberFunctionAttributesopt FunctionBody
    static this ( ) MemberFunctionAttributesopt MissingFunctionBody
```

``` {.bnf .notranslate}
StaticDestructor:
    static ~ this ( ) MemberFunctionAttributesopt FunctionBody
```

``` {.bnf .notranslate}
SharedStaticConstructor:
    shared static this ( ) MemberFunctionAttributesopt FunctionBody
    shared static this ( ) MemberFunctionAttributesopt MissingFunctionBody
```

``` {.bnf .notranslate}
SharedStaticDestructor:
    shared static ~ this ( ) MemberFunctionAttributesopt FunctionBody
    shared static ~ this ( ) MemberFunctionAttributesopt MissingFunctionBody
```

``` {.bnf .notranslate}
Invariant:
    invariant ( ) BlockStatement
    invariant BlockStatement
    invariant ( AssertArguments ) ;
```

``` {.bnf .notranslate}
NewAnonClassExpression:
    new class ConstructorArgsopt AnonBaseClassListopt AggregateBody

ConstructorArgs:
    ( NamedArgumentListopt )

AnonBaseClassList:
    SuperClassOrInterface
    SuperClassOrInterface , Interfaces
```


``` {.bnf .notranslate}
InterfaceDeclaration:
    interface Identifier ;
    interface Identifier BaseInterfaceListopt AggregateBody
    InterfaceTemplateDeclaration

BaseInterfaceList:
    : Interfaces
```


``` {.bnf .notranslate}
EnumDeclaration:
    enum Identifier EnumBody
    enum Identifier : EnumBaseType EnumBody
    AnonymousEnumDeclaration

EnumBaseType:
    Type

EnumBody:
    { EnumMembers }
    ;

EnumMembers:
    EnumMember
    EnumMember ,
    EnumMember , EnumMembers

EnumMember:
    EnumMemberAttributesopt Identifier
    EnumMemberAttributesopt Identifier = AssignExpression

EnumMemberAttributes:
    EnumMemberAttribute
    EnumMemberAttribute EnumMemberAttributes

EnumMemberAttribute:
    DeprecatedAttribute
    UserDefinedAttribute
    @ disable
```

``` {.bnf .notranslate}
AnonymousEnumDeclaration:
    enum : EnumBaseType { EnumMembers }
    enum { AnonymousEnumMembers }

AnonymousEnumMembers:
    AnonymousEnumMember
    AnonymousEnumMember ,
    AnonymousEnumMember , AnonymousEnumMembers

AnonymousEnumMember:
    EnumMember
    EnumMemberAttributesopt Type Identifier = AssignExpression
```


``` {.bnf .notranslate}
FuncDeclaration:
    StorageClassesopt BasicType FuncDeclarator FunctionBody
    StorageClassesopt BasicType FuncDeclarator MissingFunctionBody
    AutoFuncDeclaration

AutoFuncDeclaration:
    StorageClasses Identifier FuncDeclaratorSuffix FunctionBody

FuncDeclarator:
    TypeSuffixesopt Identifier FuncDeclaratorSuffix

FuncDeclaratorSuffix:
    Parameters MemberFunctionAttributesopt
    TemplateParameters Parameters MemberFunctionAttributesopt Constraintopt
```

``` {.bnf .notranslate}
Parameters:
    ( ParameterListopt )

ParameterList:
    Parameter
    Parameter , ParameterListopt
    VariadicArgumentsAttributesopt ...

Parameter:
    ParameterDeclaration
    ParameterDeclaration ...
    ParameterDeclaration = AssignExpression
    ParameterDeclaration = AssignExpression ...

ParameterDeclaration:
    ParameterAttributesopt BasicType Declarator
    ParameterAttributesopt Type

ParameterAttributes:
    ParameterStorageClass
    UserDefinedAttribute
    ParameterAttributes ParameterStorageClass
    ParameterAttributes UserDefinedAttribute

ParameterStorageClass:
    auto
    TypeCtor
    final
    in
    lazy
    out
    ref
    return
    scope

VariadicArgumentsAttributes:
    VariadicArgumentsAttribute
    VariadicArgumentsAttribute VariadicArgumentsAttributes

VariadicArgumentsAttribute:
    const
    immutable
    return
    scope
    shared
```

``` {.bnf .notranslate}
FunctionAttributes:
    FunctionAttribute
    FunctionAttribute FunctionAttributes

FunctionAttribute:
    FunctionAttributeKwd
    Property
    AtAttribute

MemberFunctionAttributes:
    MemberFunctionAttribute
    MemberFunctionAttribute MemberFunctionAttributes

MemberFunctionAttribute:
    const
    immutable
    inout
    return
    scope
    shared
    FunctionAttribute
```

``` {.bnf .notranslate}
FunctionBody:
    SpecifiedFunctionBody
    ShortenedFunctionBody

SpecifiedFunctionBody:
    doopt BlockStatement
    FunctionContractsopt InOutContractExpression doopt BlockStatement
    FunctionContractsopt InOutStatement do BlockStatement

ShortenedFunctionBody:
    InOutContractExpressionsopt => AssignExpression ;
```

``` {.bnf .notranslate}
MissingFunctionBody:
    ;
    FunctionContractsopt InOutContractExpression ;
    FunctionContractsopt InOutStatement
```

``` {.bnf .notranslate}
FunctionContracts:
    FunctionContract
    FunctionContract FunctionContracts

FunctionContract:
    InOutContractExpression
    InOutStatement

InOutContractExpressions:
    InOutContractExpression
    InOutContractExpression InOutContractExpressions

InOutContractExpression:
    InContractExpression
    OutContractExpression

InOutStatement:
    InStatement
    OutStatement
```

``` {.bnf .notranslate}
InContractExpression:
    in ( AssertArguments )

InStatement:
    in BlockStatement
```

``` {.bnf .notranslate}
OutContractExpression:
    out ( ; AssertArguments )
    out ( Identifier ; AssertArguments )

OutStatement:
    out BlockStatement
    out ( Identifier ) BlockStatement
```

``` {.bnf .notranslate}
MainFunction:
    MainReturnDecl main() FunctionBody
    MainReturnDecl main(string[] Identifier) FunctionBody

MainReturnDecl:
    void
    int
    noreturn
    auto
```

``` {.bnf .notranslate}
CMainFunction:
    extern (C) MainReturnDecl main(CmainParametersopt) BlockStatement

CmainParameters:
    int Identifier, char** Identifier
    int Identifier, char** Identifier, char** Identifier
```


``` {.bnf .notranslate}
TemplateDeclaration:
    template Identifier TemplateParameters Constraintopt { DeclDefsopt }

TemplateParameters:
    ( TemplateParameterListopt )

TemplateParameterList:
    TemplateParameter
    TemplateParameter ,
    TemplateParameter , TemplateParameterList
```

``` {.bnf .notranslate}
TemplateInstance:
    Identifier TemplateArguments

TemplateArguments:
    ! ( TemplateArgumentListopt )
    ! TemplateSingleArgument

TemplateArgumentList:
    TemplateArgument
    TemplateArgument ,
    TemplateArgument , TemplateArgumentList

TemplateSingleArgument:
    Identifier
    FundamentalType
    CharacterLiteral
    StringLiteral
    InterpolationExpressionSequence
    IntegerLiteral
    FloatLiteral
    true
    false
    null
    this
    SpecialKeyword
```

``` {.bnf .notranslate}
TemplateArgument:
    Type
    AssignExpression
    Symbol

Symbol:
    SymbolTail
    . SymbolTail

SymbolTail:
    Identifier
    Identifier . SymbolTail
    TemplateInstance
    TemplateInstance . SymbolTail
```

``` {.bnf .notranslate}
TemplateParameter:
    TemplateTypeParameter
    TemplateValueParameter
    TemplateAliasParameter
    TemplateSequenceParameter
    TemplateThisParameter
```

``` {.bnf .notranslate}
TemplateTypeParameter:
    Identifier TemplateTypeParameterSpecializationopt TemplateTypeParameterDefaultopt

TemplateTypeParameterSpecialization:
    : Type

TemplateTypeParameterDefault:
    = Type
```

``` {.bnf .notranslate}
TemplateThisParameter:
    this TemplateTypeParameter
```

``` {.bnf .notranslate}
TemplateValueParameter:
    BasicType Declarator TemplateValueParameterSpecializationopt TemplateValueParameterDefaultopt

TemplateValueParameterSpecialization:
    : ConditionalExpression

TemplateValueParameterDefault:
    = AssignExpression
    = SpecialKeyword
```

``` {.bnf .notranslate}
TemplateAliasParameter:
    alias Identifier TemplateAliasParameterSpecializationopt TemplateAliasParameterDefaultopt
    alias BasicType Declarator TemplateAliasParameterSpecializationopt TemplateAliasParameterDefaultopt

TemplateAliasParameterSpecialization:
    : Type
    : ConditionalExpression

TemplateAliasParameterDefault:
    = Type
    = ConditionalExpression
```

``` {.bnf .notranslate}
TemplateSequenceParameter:
    Identifier ...
```

``` {.bnf .notranslate}
ClassTemplateDeclaration:
    class Identifier TemplateParameters ;
    class Identifier TemplateParameters Constraintopt BaseClassListopt AggregateBody
    class Identifier TemplateParameters BaseClassListopt Constraintopt AggregateBody

InterfaceTemplateDeclaration:
    interface Identifier TemplateParameters ;
    interface Identifier TemplateParameters Constraintopt BaseInterfaceListopt AggregateBody
    interface Identifier TemplateParameters BaseInterfaceList Constraint AggregateBody

StructTemplateDeclaration:
    struct Identifier TemplateParameters ;
    struct Identifier TemplateParameters Constraintopt AggregateBody

UnionTemplateDeclaration:
    union Identifier TemplateParameters ;
    union Identifier TemplateParameters Constraintopt AggregateBody
```

``` {.bnf .notranslate}
ConstructorTemplate:
    this TemplateParameters Parameters MemberFunctionAttributesopt Constraintopt FunctionBody
    this TemplateParameters Parameters MemberFunctionAttributesopt Constraintopt MissingFunctionBody
```

``` {.bnf .notranslate}
Constraint:
    if ( Expression )
```


``` {.bnf .notranslate}
TemplateMixinDeclaration:
    mixin template Identifier TemplateParameters Constraintopt { DeclDefsopt }

TemplateMixin:
    mixin MixinTemplateName TemplateArgumentsopt Identifieropt ;
    mixin Identifier = MixinTemplateName TemplateArgumentsopt ;

MixinTemplateName:
    . MixinQualifiedIdentifier
    MixinQualifiedIdentifier
    Typeof . MixinQualifiedIdentifier

MixinQualifiedIdentifier:
    Identifier
    Identifier . MixinQualifiedIdentifier
    TemplateInstance . MixinQualifiedIdentifier
```


``` {.bnf .notranslate}
ConditionalDeclaration:
    Condition DeclarationBlock
    Condition DeclarationBlock else DeclarationBlock
    Condition : DeclDefsopt
    Condition DeclarationBlock else : DeclDefsopt

ConditionalStatement:
    Condition NoScopeNonEmptyStatement
    Condition NoScopeNonEmptyStatement else NoScopeNonEmptyStatement
```

``` {.bnf .notranslate}
Condition:
    VersionCondition
    DebugCondition
    StaticIfCondition
```

``` {.bnf .notranslate}
VersionCondition:
    version ( Identifier )
    version ( unittest )
    version ( assert )
```

``` {.bnf .notranslate}
VersionSpecification:
    version = Identifier ;
```

``` {.bnf .notranslate}
DebugCondition:
    debug
    debug ( Identifier )
```

``` {.bnf .notranslate}
DebugSpecification:
    debug = Identifier ;
```

``` {.bnf .notranslate}
StaticIfCondition:
    static if ( AssignExpression )
```

``` {.bnf .notranslate}
StaticForeach:
    static AggregateForeach
    static RangeForeach

StaticForeachDeclaration:
    StaticForeach DeclarationBlock
    StaticForeach : DeclDefsopt

StaticForeachStatement:
    StaticForeach NoScopeNonEmptyStatement
```

``` {.bnf .notranslate}
StaticAssert:
    static assert ( ArgumentList ) ;
```


``` {.bnf .notranslate}
TraitsExpression:
    __traits ( TraitsKeyword , TraitsArguments )

TraitsKeyword:
    isAbstractClass
    isArithmetic
    isAssociativeArray
    isFinalClass
    isPOD
    isNested
    isFuture
    isDeprecated
    isFloating
    isIntegral
    isScalar
    isStaticArray
    isUnsigned
    isDisabled
    isVirtualFunction
    isVirtualMethod
    isAbstractFunction
    isFinalFunction
    isStaticFunction
    isOverrideFunction
    isTemplate
    isRef
    isOut
    isLazy
    isReturnOnStack
    isCopyable
    isZeroInit
    isModule
    isPackage
    isCOMClass
    hasMember
    hasCopyConstructor
    hasMoveConstructor
    hasPostblit
    identifier
    fullyQualifiedName
    getAliasThis
    getAttributes
    getBitfieldOffset
    getBitfieldWidth
    getFunctionAttributes
    getFunctionVariadicStyle
    getLinkage
    getLocation
    getMember
    getOverloads
    getParameterStorageClasses
    getPointerBitmap
    getCppNamespaces
    getVisibility
    getProtection
    getTargetInfo
    getVirtualFunctions
    getVirtualMethods
    getUnitTests
    parent
    child
    classInstanceSize
    classInstanceAlignment
    getVirtualIndex
    allMembers
    derivedMembers
    isSame
    compiles
    toType
    initSymbol
    parameters
    fullyQualifiedName

TraitsArguments:
    TraitsArgument
    TraitsArgument , TraitsArguments

TraitsArgument:
    AssignExpression
    Type
```


``` {.bnf .notranslate}
UnitTest:
    unittest BlockStatement
```


``` {.bnf .notranslate}
AsmStatement:
    asm FunctionAttributesopt { AsmInstructionListopt }

AsmInstructionList:
    AsmInstruction ;
    AsmInstruction ; AsmInstructionList
```

``` {.bnf .notranslate}
AsmInstruction:
    Identifier : AsmInstruction
    align IntegerExpression
    even
    naked
    db Operands
    ds Operands
    di Operands
    dl Operands
    df Operands
    dd Operands
    de Operands
    db StringLiteral
    ds StringLiteral
    di StringLiteral
    dl StringLiteral
    dw StringLiteral
    dq StringLiteral
    Opcode
    Opcode Operands

Opcode:
    Identifier
    int
    in
    out

Operands:
    Operand
    Operand , Operands
```

``` {.bnf .notranslate}
IntegerExpression:
    IntegerLiteral
    Identifier
```

``` {.bnf .notranslate}
Register:
    AL
    AH
    AX
    EAX

    BL
    BH
    BX
    EBX

    CL
    CH
    CX
    ECX

    DL
    DH
    DX
    EDX

    BP
    EBP

    SP
    ESP

    DI
    EDI

    SI
    ESI

    ES
    CS
    SS
    DS
    GS
    FS

    CR0
    CR2
    CR3
    CR4

    DR0
    DR1
    DR2
    DR3
    DR6
    DR7

    TR3
    TR4
    TR5
    TR6
    TR7

    ST

    ST(0)
    ST(1)
    ST(2)
    ST(3)
    ST(4)
    ST(5)
    ST(6)
    ST(7)

    MM0
    MM1
    MM2
    MM3
    MM4
    MM5
    MM6
    MM7

    XMM0
    XMM1
    XMM2
    XMM3
    XMM4
    XMM5
    XMM6
    XMM7
```

``` {.bnf .notranslate}
Register64:
    RAX
    RBX
    RCX
    RDX

    BPL
    RBP

    SPL
    RSP

    DIL
    RDI

    SIL
    RSI

    R8B
    R8W
    R8D
    R8

    R9B
    R9W
    R9D
    R9

    R10B
    R10W
    R10D
    R10

    R11B
    R11W
    R11D
    R11

    R12B
    R12W
    R12D
    R12

    R13B
    R13W
    R13D
    R13

    R14B
    R14W
    R14D
    R14

    R15B
    R15W
    R15D
    R15

    XMM8
    XMM9
    XMM10
    XMM11
    XMM12
    XMM13
    XMM14
    XMM15

    YMM0
    YMM1
    YMM2
    YMM3
    YMM4
    YMM5
    YMM6
    YMM7

    YMM8
    YMM9
    YMM10
    YMM11
    YMM12
    YMM13
    YMM14
    YMM15
```

``` {.bnf .notranslate}
Operand:
    AsmExp

AsmExp:
    AsmLogOrExp
    AsmLogOrExp ? AsmExp : AsmExp

AsmLogOrExp:
    AsmLogAndExp
    AsmLogOrExp || AsmLogAndExp

AsmLogAndExp:
    AsmOrExp
    AsmLogAndExp && AsmOrExp

AsmOrExp:
    AsmXorExp
    AsmOrExp | AsmXorExp

AsmXorExp:
    AsmAndExp
    AsmXorExp ^ AsmAndExp

AsmAndExp:
    AsmEqualExp
    AsmAndExp & AsmEqualExp

AsmEqualExp:
    AsmRelExp
    AsmEqualExp == AsmRelExp
    AsmEqualExp != AsmRelExp

AsmRelExp:
    AsmShiftExp
    AsmRelExp < AsmShiftExp
    AsmRelExp <= AsmShiftExp
    AsmRelExp > AsmShiftExp
    AsmRelExp >= AsmShiftExp

AsmShiftExp:
    AsmAddExp
    AsmShiftExp << AsmAddExp
    AsmShiftExp >> AsmAddExp
    AsmShiftExp >>> AsmAddExp

AsmAddExp:
    AsmMulExp
    AsmAddExp + AsmMulExp
    AsmAddExp - AsmMulExp

AsmMulExp:
    AsmBrExp
    AsmMulExp * AsmBrExp
    AsmMulExp / AsmBrExp
    AsmMulExp % AsmBrExp

AsmBrExp:
    AsmUnaExp
    AsmBrExp [ AsmExp ]

AsmUnaExp:
    AsmTypePrefix AsmExp
    offsetof AsmExp
    seg AsmExp
    + AsmUnaExp
    - AsmUnaExp
    ! AsmUnaExp
    ~ AsmUnaExp
    AsmPrimaryExp

AsmPrimaryExp:
    IntegerLiteral
    FloatLiteral
    __LOCAL_SIZE
    $
    Register
    Register : AsmExp
    Register64
    Register64 : AsmExp
    DotIdentifier
    this

DotIdentifier:
    Identifier
    Identifier . DotIdentifier
    FundamentalType . Identifier
```

``` {.bnf .notranslate}
AsmTypePrefix:
    near ptr
    far ptr
    word ptr
    dword ptr
    qword ptr
    FundamentalType ptr
```

``` {.bnf .notranslate}
GccAsmStatement:
    asm FunctionAttributesopt { GccAsmInstructionList }

GccAsmInstructionList:
    GccAsmInstruction ;
    GccAsmInstruction ; GccAsmInstructionList

GccAsmInstruction:
    GccBasicAsmInstruction
    GccExtAsmInstruction
    GccGotoAsmInstruction

GccBasicAsmInstruction:
    AssignExpression

GccExtAsmInstruction:
    AssignExpression : GccAsmOperandsopt
    AssignExpression : GccAsmOperandsopt : GccAsmOperandsopt
    AssignExpression : GccAsmOperandsopt : GccAsmOperandsopt : GccAsmClobbersopt

GccGotoAsmInstruction:
    AssignExpression : : GccAsmOperandsopt : GccAsmClobbersopt : GccAsmGotoLabelsopt

GccAsmOperands:
    GccSymbolicNameopt StringLiteral ( AssignExpression )
    GccSymbolicNameopt StringLiteral ( AssignExpression ) , GccAsmOperands

GccSymbolicName:
    [ Identifier ]

GccAsmClobbers:
    StringLiteral
    StringLiteral , GccAsmClobbers

GccAsmGotoLabels:
    Identifier
    Identifier , GccAsmGotoLabels
```


``` {.bnf .notranslate}
NamedCharacterEntity:
    & Identifier ;
```


``` {.bnf .notranslate}
MangledName:
    _D QualifiedName Type
    _D QualifiedName Z        // Internal
```

``` {.bnf .notranslate}
QualifiedName:
    SymbolFunctionName
    SymbolFunctionName QualifiedName

SymbolFunctionName:
    SymbolName
    SymbolName TypeFunctionNoReturn
    SymbolName M TypeModifiersopt TypeFunctionNoReturn
```

``` {.bnf .notranslate}
SymbolName:
    LName
    TemplateInstanceName
    IdentifierBackRef
    0                         // anonymous symbols
```

``` {.bnf .notranslate}
TemplateInstanceName:
    TemplateID LName TemplateArgs Z

TemplateID:
    __T
    __U        // for symbols declared inside template constraint

TemplateArgs:
    TemplateArg
    TemplateArg TemplateArgs

TemplateArg:
    TemplateArgX
    H TemplateArgX
```

``` {.bnf .notranslate}
TemplateArgX:
    T Type
    V Type Value
    S QualifiedName
    X Number ExternallyMangledName
```

``` {.bnf .notranslate}
Values:
    Value
    Value Values

Value:
    n
    i Number
    N Number
    e HexFloat
    c HexFloat c HexFloat
    CharWidth Number _ HexDigits
    A Number Values
    S Number Values
    f MangledName

HexFloat:
    NAN
    INF
    NINF
    N HexDigits P Exponent
    HexDigits P Exponent

Exponent:
    N Number
    Number

HexDigits:
    HexDigit
    HexDigit HexDigits

HexDigit:
    Digit
    A
    B
    C
    D
    E
    F

CharWidth:
    a
    w
    d
```

``` {.bnf .notranslate}
Name:
    Namestart
    Namestart Namechars

Namestart:
    _
    Alpha

Namechar:
    Namestart
    Digit

Namechars:
    Namechar
    Namechar Namechars
```

``` {.bnf .notranslate}
LName:
    Number Name
    Number __S Number    // function-local parent symbols

Number:
    Digit
    Digit Number

Digit:
    0
    1
    2
    3
    4
    5
    6
    7
    8
    9
```

``` {.bnf .notranslate}
TypeBackRef:
    Q NumberBackRef

IdentifierBackRef:
    Q NumberBackRef

NumberBackRef:
    lower-case-letter
    upper-case-letter NumberBackRef
```

``` {.bnf .notranslate}
Type:
    TypeModifiersopt TypeX
    TypeBackRef

TypeX:
    TypeArray
    TypeStaticArray
    TypeAssocArray
    TypePointer
    TypeFunction
    TypeIdent
    TypeClass
    TypeStruct
    TypeEnum
    TypeTypedef
    TypeDelegate
    TypeVoid
    TypeByte
    TypeUbyte
    TypeShort
    TypeUshort
    TypeInt
    TypeUint
    TypeLong
    TypeUlong
    TypeCent
    TypeUcent
    TypeFloat
    TypeDouble
    TypeReal
    TypeIfloat
    TypeIdouble
    TypeIreal
    TypeCfloat
    TypeCdouble
    TypeCreal
    TypeBool
    TypeChar
    TypeWchar
    TypeDchar
    TypeNoreturn
    TypeNull
    TypeTuple
    TypeVector

TypeModifiers:
    Const
    Wild
    Wild Const
    Shared
    Shared Const
    Shared Wild
    Shared Wild Const
    Immutable

Shared:
    O

Const:
    x

Immutable:
    y

Wild:
    Ng

TypeArray:
    A Type

TypeStaticArray:
    G Number Type

TypeAssocArray:
    H Type Type

TypePointer:
    P Type

TypeVector:
    Nh Type

TypeFunction:
    TypeFunctionNoReturn Type

TypeFunctionNoReturn:
    CallConvention FuncAttrsopt Parametersopt ParamClose

CallConvention:
    F       // D
    U       // C
    W       // Windows
    R       // C++
    Y       // Objective-C

FuncAttrs:
    FuncAttr
    FuncAttr FuncAttrs

FuncAttr:
    FuncAttrPure
    FuncAttrNothrow
    FuncAttrRef
    FuncAttrProperty
    FuncAttrNogc
    FuncAttrReturn
    FuncAttrScope
    FuncAttrTrusted
    FuncAttrSafe
    FuncAttrLive
```

``` {.bnf .notranslate}
FuncAttrPure:
    Na

FuncAttrNogc:
    Ni

FuncAttrNothrow:
    Nb

FuncAttrProperty:
    Nd

FuncAttrRef:
    Nc

FuncAttrReturn:
    Nj

FuncAttrScope:
    Nl

FuncAttrTrusted:
    Ne

FuncAttrSafe:
    Nf

FuncAttrLive:
    Nm

Parameters:
    Parameter
    Parameter Parameters

Parameter:
    Parameter2
    M Parameter2     // scope
    Nk Parameter2    // return

Parameter2:
    Type
    I Type     // in
    J Type     // out
    K Type     // ref
    L Type     // lazy

ParamClose:
    X     // variadic T t...) style
    Y     // variadic T t,...) style
    Z     // not variadic

TypeIdent:
    I QualifiedName

TypeClass:
    C QualifiedName

TypeStruct:
    S QualifiedName

TypeEnum:
    E QualifiedName

TypeTypedef:
    T QualifiedName

TypeDelegate:
    D TypeModifiersopt TypeFunction

TypeVoid:
    v

TypeByte:
    g

TypeUbyte:
    h

TypeShort:
    s

TypeUshort:
    t

TypeInt:
    i

TypeUint:
    k

TypeLong:
    l

TypeUlong:
    m

TypeCent:
    zi

TypeUcent:
    zk

TypeFloat:
    f

TypeDouble:
    d

TypeReal:
    e

TypeIfloat:
    o

TypeIdouble:
    p

TypeIreal:
    j

TypeCfloat:
    q

TypeCdouble:
    r

TypeCreal:
    c

TypeBool:
    b

TypeChar:
    a

TypeWchar:
    u

TypeDchar:
    w

TypeNoreturn:
    Nn

TypeNull:
    n

TypeTuple:
    B Parameters Z
```


``` {.bnf .notranslate}
EnumDeclaration:
    enum Identifier : EnumBaseType EnumBody

EnumBaseType:
    Type
```