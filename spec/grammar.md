# D Grammar

After the [lexical analyzer](../spec/lex.html) has created tokens from
the source text, the tokens are parsed into the following key
constructs:

- A [*Module*](../spec/module.html#Module) normally has
  [*DeclDef*](../spec/module.html#DeclDef)s.
- *DeclDef* can be a
  [*Declaration*](../spec/declaration.html#Declaration).
- *Declaration* includes
  [*VarDeclarations*](../spec/declaration.html#VarDeclarations),
  [*FuncDeclaration*](../spec/function.html#FuncDeclaration) and
  [*AggregateDeclaration*](../spec/declaration.html#AggregateDeclaration)
  (e.g. class and struct declarations).

**Note:** Many nodes are omitted from these diagrams.

<img src="../images/declaration.svg" id="conversions"
alt="Declaration sub nodes" />

- *VarDeclarations* declares one or more variables with a
  [*Type*](../spec/type.html#Type).
- Each concrete *AggregateDeclaration* has *DeclDef* members.
- *FuncDeclaration* can have a
  [*BlockStatement*](../spec/statement.html#BlockStatement).
- *BlockStatement* can have
  [*Statement*](../spec/statement.html#Statement)s.
- *Statement* includes *BlockStatement*,
  [*DeclarationStatement*](../spec/statement.html#DeclarationStatement),
  [*ExpressionStatement*](../spec/statement.html#ExpressionStatement)
  and control-flow statements.

<img src="../images/statement.svg" id="conversions"
alt="Statement sub nodes" />

- *DeclarationStatement* has a *Declaration*.
- *ExpressionStatement* has an
  [*Expression*](../spec/expression.html#Expression).
- *Expression* includes
  [*PrimaryExpression*](../spec/expression.html#PrimaryExpression),
  [*AssignExpression*](../spec/expression.html#AssignExpression) and
  [*PostfixExpression*](../spec/expression.html#PostfixExpression) (e.g.
  for a function call).

<img src="../images/expression.svg" id="conversions"
alt="Expression sub nodes" />

- *PrimaryExpression* includes
  [*Identifier*](../spec/lex.html#Identifier) and
  [*LiteralExpression*](../spec/expression.html#LiteralExpression).
- *AssignExpression* and *PostfixExpression* each have at least one kind
  of *Expression*.
- Every *Expression* has a [*Type*](../spec/type.html#Type).

**Note:** The remainder of this page is auto-generated, see the other
pages for semantic details.

## Modules

``` bnf
Module:
    ModuleDeclaration
    ModuleDeclarationopt DeclDefs

DeclDefs:
    DeclDef
    DeclDef DeclDefs

DeclDef:
    AttributeSpecifier
    AliasAssign
    Declaration
    AggregateMember
    UnitTest
    StaticConstructor
    StaticDestructor
    SharedStaticConstructor
    SharedStaticDestructor
    DebugSpecification
    VersionSpecification
    MixinDeclaration
    EmptyDeclaration

AggregateMember:
    Constructor
    NewDeclaration
    Destructor
    Postblit
    Invariant
    AliasThis

EmptyDeclaration:
    ;
```

``` bnf
ModuleDeclaration:
    ModuleAttributesopt module ModuleFullyQualifiedName Editionopt ;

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

``` bnf
Packages:
    PackageName
    Packages . PackageName

PackageName:
    Identifier
```

``` bnf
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

``` bnf
MixinDeclaration:
    mixin ( ArgumentList ) ;
```

## Declarations

``` bnf
Declaration:
    FuncDeclaration
    VarDeclarations
    AliasDeclaration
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

``` bnf
AggregateDeclaration:
    ClassDeclaration
    InterfaceDeclaration
    StructDeclaration
    UnionDeclaration
```

``` bnf
VarDeclarations:
    StorageClassesopt BasicType TypeSuffixesopt IdentifierInitializers ;
    AutoDeclaration
    TuplePattern = AssignExpression ;

IdentifierInitializers:
    IdentifierInitializer
    IdentifierInitializer , IdentifierInitializers

IdentifierInitializer:
    Identifier
    Identifier TemplateParametersopt = Initializer
    BitfieldDeclarator
    BitfieldDeclarator = Initializer

BitfieldDeclarator:
    : AssignExpression
    Identifier : ConditionalExpression

Declarator:
    TypeSuffixesopt Identifier
```

``` bnf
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

``` bnf
Initializer:
    VoidInitializer
    NonVoidInitializer

NonVoidInitializer:
    ArrayInitializer
    StructInitializer
    AssignExpression
```

``` bnf
VoidInitializer:
    void
```

``` bnf
AutoDeclaration:
    StorageClasses AutoAssignments ;

AutoAssignments:
    AutoAssignment
    AutoAssignments , AutoAssignment

AutoAssignment:
    Identifier TemplateParametersopt = Initializer
    TuplePattern = AssignExpression
```

``` bnf
TuplePattern:
    ( TuplePatternComponents )

TuplePatternComponents:
    TuplePatternComponent ,
    TuplePatternComponent , TuplePatternComponent
    TuplePatternComponent , TuplePatternComponents

TuplePatternComponent:
    StorageClassesopt Identifier
    StorageClassesopt BasicType TypeSuffixesopt Identifier
    StorageClassesopt TuplePattern
```

``` bnf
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

``` bnf
AliasAssign:
    Identifier = Type
```

``` bnf
AliasReassignment:
    Identifier = StorageClassesopt Type
    Identifier = FunctionLiteral
    Identifier = StorageClassesopt BasicType Parameters MemberFunctionAttributesopt
```

## Types

``` bnf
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
    void
    ArithmeticType

ArithmeticType:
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

``` bnf
Typeof:
    typeof ( Expression )
    typeof ( return )
```

``` bnf
MixinType:
    mixin ( ArgumentList )
```

## Attributes

``` bnf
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
    __rvalue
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
    @ __ctfe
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

``` bnf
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

``` bnf
AlignAttribute:
    align ( default )
    align
    align ( AssignExpression )
```

``` bnf
DeprecatedAttribute:
    deprecated
    deprecated ( AssignExpression )
```

``` bnf
VisibilityAttribute:
    export
    package
    package ( QualifiedIdentifier )
    private
    protected
    public
```

``` bnf
UserDefinedAttribute:
    @ ( TemplateArgumentList )
    @ TemplateSingleArgument
    @ Identifier ( NamedArgumentListopt )
    @ TemplateInstance
    @ TemplateInstance ( NamedArgumentListopt )
```

## Pragmas

``` bnf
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

## Expressions

``` bnf
Expression:
    CommaExpression
```

``` bnf
CommaExpression:
    AssignExpression
    CommaExpression , AssignExpression
```

``` bnf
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

``` bnf
ConditionalExpression:
    OrOrExpression
    OrOrExpression ? Expression : ConditionalExpression
```

``` bnf
OrOrExpression:
    AndAndExpression
    OrOrExpression || AndAndExpression
```

``` bnf
AndAndExpression:
    OrExpression
    AndAndExpression && OrExpression
```

``` bnf
OrExpression:
    XorExpression
    OrExpression | XorExpression
```

``` bnf
XorExpression:
    AndExpression
    XorExpression ^ AndExpression
```

``` bnf
AndExpression:
    CmpExpression
    AndExpression & CmpExpression
```

``` bnf
CmpExpression:
    EqualExpression
    IdentityExpression
    RelExpression
    InExpression
    ShiftExpression
```

``` bnf
EqualExpression:
    ShiftExpression == ShiftExpression
    ShiftExpression != ShiftExpression
```

``` bnf
IdentityExpression:
    ShiftExpression is ShiftExpression
    ShiftExpression ! is ShiftExpression
```

``` bnf
RelExpression:
    ShiftExpression < ShiftExpression
    ShiftExpression <= ShiftExpression
    ShiftExpression > ShiftExpression
    ShiftExpression >= ShiftExpression
```

``` bnf
InExpression:
    ShiftExpression in ShiftExpression
    ShiftExpression ! in ShiftExpression
```

``` bnf
ShiftExpression:
    AddExpression
    ShiftExpression << AddExpression
    ShiftExpression >> AddExpression
    ShiftExpression >>> AddExpression
```

``` bnf
AddExpression:
    MulExpression
    AddExpression + MulExpression
    AddExpression - MulExpression
    AddExpression ~ MulExpression
```

``` bnf
MulExpression:
    UnaryExpression
    MulExpression * UnaryExpression
    MulExpression / UnaryExpression
    MulExpression % UnaryExpression
```

``` bnf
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

``` bnf
ComplementExpression:
    ~ UnaryExpression
```

``` bnf
DeleteExpression:
    delete UnaryExpression
```

``` bnf
CastExpression:
    cast ( Type ) UnaryExpression
    CastQual
```

``` bnf
CastQual:
    cast ( TypeCtorsopt ) UnaryExpression
```

``` bnf
ThrowExpression:
    throw AssignExpression
```

``` bnf
PowExpression:
    PostfixExpression
    PostfixExpression ^^ UnaryExpression
```

``` bnf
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

``` bnf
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

``` bnf
IndexOperation:
    [ ArgumentList ]
```

``` bnf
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

``` bnf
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

``` bnf
ArrayLiteral:
    [ ArgumentListopt ]
```

``` bnf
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

``` bnf
FunctionLiteral:
    function RefOrAutoRefopt BasicTypeWithSuffixesopt ParameterWithAttributesopt FunctionLiteralBody
    delegate RefOrAutoRefopt BasicTypeWithSuffixesopt ParameterWithMemberAttributesopt FunctionLiteralBody
    RefOrAutoRefopt ParameterWithMemberAttributes FunctionLiteralBody
    BlockStatement
    Identifier => AssignExpression

RefOrAutoRef:
    ref
    auto ref

BasicTypeWithSuffixes:
    BasicType TypeSuffixesopt

ParameterWithAttributes:
    Parameters FunctionAttributesopt

ParameterWithMemberAttributes:
    Parameters MemberFunctionAttributesopt

FunctionLiteralBody:
    => AssignExpression
    SpecifiedFunctionBody
```

``` bnf
AssertExpression:
    assert ( AssertArguments )

AssertArguments:
    AssignExpression
    AssignExpression ,
    AssignExpression , AssignExpression
    AssignExpression , AssignExpression ,
```

``` bnf
MixinExpression:
    mixin ( ArgumentList )
```

``` bnf
ImportExpression:
    import ( AssignExpression )
```

``` bnf
NewExpression:
    new PlacementExpressionopt Type
    new PlacementExpressionopt Type [ AssignExpression ]
    new PlacementExpressionopt Type ( NamedArgumentListopt )
    NewAnonClassExpression

PlacementExpression:
    ( AssignExpression )
```

``` bnf
TypeidExpression:
    typeid ( Type )
    typeid ( Expression )
```

``` bnf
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

``` bnf
RvalueExpression:
    __rvalue ( AssignExpression )
```

``` bnf
SpecialKeyword:
    __FILE__
    __FILE_FULL_PATH__
    __MODULE__
    __LINE__
    __FUNCTION__
    __PRETTY_FUNCTION__
```

## Statements

``` bnf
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

``` bnf
ScopeStatement:
    NonEmptyStatement
    BlockStatement
```

``` bnf
ScopeBlockStatement:
    BlockStatement
```

``` bnf
LabeledStatement:
    Identifier :
    Identifier : Statement
```

``` bnf
BlockStatement:
    { }
    { StatementList }

StatementList:
    Statement
    Statement StatementList
```

``` bnf
ExpressionStatement:
    Expression ;
```

``` bnf
DeclarationStatement:
    StorageClassesopt Declaration
```

``` bnf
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

``` bnf
WhileStatement:
    while ( IfCondition ) ScopeStatement
```

``` bnf
DoStatement:
    do ScopeStatement  while ( Expression ) ;
```

``` bnf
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

``` bnf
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
    ForeachTypeAttributesopt ForeachTuplePattern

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

``` bnf
ForeachTuplePattern:
    ( ForeachTupleComponents )

ForeachTupleComponents:
    ForeachTupleComponent ,
    ForeachTupleComponent , ForeachTupleComponent
    ForeachTupleComponent , ForeachTupleComponents

ForeachTupleComponent:
    ForeachTypeAttributesopt Identifier
    ForeachTypeAttributesopt BasicType TypeSuffixesopt Identifier
    ForeachTypeAttributesopt ForeachTuplePattern
```

``` bnf
RangeForeach:
    Foreach ( ForeachType ; LwrExpression .. UprExpression )

LwrExpression:
    Expression

UprExpression:
    Expression

ForeachRangeStatement:
    RangeForeach ScopeStatement
```

``` bnf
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

``` bnf
CaseRangeStatement:
    case FirstExp : .. case LastExp : ScopeStatementListopt

FirstExp:
    AssignExpression

LastExp:
    AssignExpression
```

``` bnf
FinalSwitchStatement:
    final SwitchStatement
```

``` bnf
ContinueStatement:
    continue Identifieropt ;
```

``` bnf
BreakStatement:
    break Identifieropt ;
```

``` bnf
ReturnStatement:
    return Expressionopt ;
```

``` bnf
GotoStatement:
    goto Identifier ;
    goto default ;
    goto case ;
    goto case Expression ;
```

``` bnf
WithStatement:
    with ( IfCondition ) ScopeStatement
    with ( Symbol ) ScopeStatement
```

``` bnf
SynchronizedStatement:
    synchronized ScopeStatement
    synchronized ( Expression ) ScopeStatement
```

``` bnf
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

``` bnf
ScopeGuardStatement:
    scope ( exit ) NonEmptyOrScopeBlockStatement
    scope ( success ) NonEmptyOrScopeBlockStatement
    scope ( failure ) NonEmptyOrScopeBlockStatement
```

``` bnf
AsmStatement:
    asm FunctionAttributesopt { AsmInstructionListopt }

AsmInstructionList:
    AsmInstruction ;
    AsmInstruction ; AsmInstructionList
```

``` bnf
MixinStatement:
    mixin ( ArgumentList ) ;
```

## Arrays

``` bnf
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

## Structs and Unions

``` bnf
StructDeclaration:
    struct Identifier ;
    struct Identifier AggregateBody
    StructTemplateDeclaration
    AnonStructDeclaration

AnonStructDeclaration:
    struct AggregateBody
```

``` bnf
AggregateBody:
    { DeclDefsopt }
```

``` bnf
NewDeclaration:
    new ( ) ;
```

``` bnf
UnionDeclaration:
    union Identifier ;
    union Identifier AggregateBody
    UnionTemplateDeclaration
    AnonUnionDeclaration

AnonUnionDeclaration:
    union AggregateBody
```

``` bnf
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

``` bnf
Postblit:
    this ( this ) MemberFunctionAttributesopt FunctionBody
    this ( this ) MemberFunctionAttributesopt MissingFunctionBody
```

``` bnf
Invariant:
    invariant ( ) BlockStatement
    invariant BlockStatement
    invariant ( AssertArguments ) ;
```

``` bnf
AliasThis:
    alias Identifier this ;
    alias this = Identifier ;
```

## Classes

``` bnf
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

``` bnf
Constructor:
    this Parameters MemberFunctionAttributesopt FunctionBody
    this Parameters MemberFunctionAttributesopt MissingFunctionBody
    ConstructorTemplate
```

``` bnf
Destructor:
    ~ this ( ) MemberFunctionAttributesopt FunctionBody
    ~ this ( ) MemberFunctionAttributesopt MissingFunctionBody
```

``` bnf
StaticConstructor:
    static this ( ) MemberFunctionAttributesopt FunctionBody
    static this ( ) MemberFunctionAttributesopt MissingFunctionBody
```

``` bnf
StaticDestructor:
    static ~ this ( ) MemberFunctionAttributesopt FunctionBody
```

``` bnf
SharedStaticConstructor:
    shared static this ( ) MemberFunctionAttributesopt FunctionBody
    shared static this ( ) MemberFunctionAttributesopt MissingFunctionBody
```

``` bnf
SharedStaticDestructor:
    shared static ~ this ( ) MemberFunctionAttributesopt FunctionBody
    shared static ~ this ( ) MemberFunctionAttributesopt MissingFunctionBody
```

``` bnf
Invariant:
    invariant ( ) BlockStatement
    invariant BlockStatement
    invariant ( AssertArguments ) ;
```

``` bnf
NewAnonClassExpression:
    new PlacementExpressionopt class ConstructorArgsopt AnonBaseClassListopt AggregateBody

ConstructorArgs:
    ( NamedArgumentListopt )

AnonBaseClassList:
    SuperClassOrInterface
    SuperClassOrInterface , Interfaces
```

## Interfaces

``` bnf
InterfaceDeclaration:
    interface Identifier ;
    interface Identifier BaseInterfaceListopt AggregateBody
    InterfaceTemplateDeclaration

BaseInterfaceList:
    : Interfaces
```

## Enums

``` bnf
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

``` bnf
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

## Functions

``` bnf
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

``` bnf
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
    ParameterAttributesopt ParameterTuplePattern
    ParameterAttributesopt ParameterTuplePattern = AssignExpression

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

``` bnf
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
    return refopt
    scope
    shared
    FunctionAttribute
```

``` bnf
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

``` bnf
MissingFunctionBody:
    ;
    FunctionContractsopt InOutContractExpression ;
    FunctionContractsopt InOutStatement
```

``` bnf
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

``` bnf
InContractExpression:
    in ( AssertArguments )

InStatement:
    in BlockStatement
```

``` bnf
OutContractExpression:
    out ( ; AssertArguments )
    out ( Identifier ; AssertArguments )

OutStatement:
    out BlockStatement
    out ( Identifier ) BlockStatement
```

``` bnf
ParameterTuplePattern:
    ( ParameterTupleComponents )

ParameterTupleComponents:
    ParameterTupleComponent ,
    ParameterTupleComponent , ParameterTupleComponent
    ParameterTupleComponent , ParameterTupleComponents

ParameterTupleComponent:
    ParameterAttributesopt Identifier
    ParameterAttributesopt BasicType TypeSuffixesopt Identifier
    ParameterAttributesopt ParameterTuplePattern
```

``` bnf
MainFunction:
    MainReturnDecl main() FunctionBody
    MainReturnDecl main(string[] Identifier) FunctionBody

MainReturnDecl:
    void
    int
    noreturn
    auto
```

``` bnf
CMainFunction:
    extern (C) MainReturnDecl main(CmainParametersopt) BlockStatement

CmainParameters:
    int Identifier, char** Identifier
    int Identifier, char** Identifier, char** Identifier
```

## Templates

``` bnf
TemplateDeclaration:
    template Identifier TemplateParameters Constraintopt { DeclDefsopt }

TemplateParameters:
    ( TemplateParameterListopt )

TemplateParameterList:
    TemplateParameter
    TemplateParameter ,
    TemplateParameter , TemplateParameterList
```

``` bnf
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
    Vector
```

``` bnf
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

``` bnf
TemplateParameter:
    TemplateTypeParameter
    TemplateValueParameter
    TemplateAliasParameter
    TemplateSequenceParameter
    TemplateThisParameter
```

``` bnf
TemplateTypeParameter:
    Identifier TemplateTypeParameterSpecializationopt TemplateTypeParameterDefaultopt

TemplateTypeParameterSpecialization:
    : Type

TemplateTypeParameterDefault:
    = Type
```

``` bnf
TemplateThisParameter:
    this TemplateTypeParameter
```

``` bnf
TemplateValueParameter:
    BasicType Declarator TemplateValueParameterSpecializationopt TemplateValueParameterDefaultopt

TemplateValueParameterSpecialization:
    : ConditionalExpression

TemplateValueParameterDefault:
    = AssignExpression
    = SpecialKeyword
```

``` bnf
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

``` bnf
TemplateSequenceParameter:
    Identifier ...
```

``` bnf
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

``` bnf
ConstructorTemplate:
    this TemplateParameters Parameters MemberFunctionAttributesopt Constraintopt FunctionBody
    this TemplateParameters Parameters MemberFunctionAttributesopt Constraintopt MissingFunctionBody
```

``` bnf
Constraint:
    if ( Expression )
```

## Template Mixins

``` bnf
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

## Conditional Compilation

``` bnf
ConditionalDeclaration:
    Condition DeclarationBlock
    Condition DeclarationBlock else DeclarationBlock
    Condition : DeclDefsopt
    Condition DeclarationBlock else : DeclDefsopt

ConditionalStatement:
    Condition NoScopeNonEmptyStatement
    Condition NoScopeNonEmptyStatement else NoScopeNonEmptyStatement
```

``` bnf
Condition:
    VersionCondition
    DebugCondition
    StaticIfCondition
```

``` bnf
VersionCondition:
    version ( Identifier )
    version ( unittest )
    version ( assert )
```

``` bnf
VersionSpecification:
    version = Identifier ;
```

``` bnf
DebugCondition:
    debug
    debug ( Identifier )
```

``` bnf
DebugSpecification:
    debug = Identifier ;
```

``` bnf
StaticIfCondition:
    static if ( AssignExpression )
```

``` bnf
StaticForeachDeclaration:
    StaticForeach DeclarationBlock
    StaticForeach : DeclDefsopt

StaticForeachStatement:
    StaticForeach NoScopeNonEmptyStatement

StaticForeach:
    static AggregateForeach
    static RangeForeach
```

``` bnf
StaticAssert:
    static assert ( ArgumentList ) ;
```

## Traits

``` bnf
TraitsExpression:
    __traits ( TraitsKeyword , TraitsArguments )

TraitsKeyword:
    isAbstractClass
    isArithmetic
    isOverlapped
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
    needsDestruction
    identifier
    fullyQualifiedName
    getAliasThis
    getAttributes
    isBitfield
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

TraitsArguments:
    TraitsArgument
    TraitsArgument , TraitsArguments

TraitsArgument:
    AssignExpression
    Type
```

## Unit Tests

``` bnf
UnitTest:
    unittest BlockStatement
```

## D x86 Inline Assembler

``` bnf
AsmStatement:
    asm FunctionAttributesopt { AsmInstructionListopt }

AsmInstructionList:
    AsmInstruction ;
    AsmInstruction ; AsmInstructionList
```

``` bnf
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

``` bnf
IntegerExpression:
    IntegerLiteral
    Identifier
```

``` bnf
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

``` bnf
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

``` bnf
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

``` bnf
AsmTypePrefix:
    near ptr
    far ptr
    word ptr
    dword ptr
    qword ptr
    FundamentalType ptr
```

``` bnf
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
    GccAsmStringExpression

GccExtAsmInstruction:
    GccAsmStringExpression : GccAsmOperandsopt
    GccAsmStringExpression : GccAsmOperandsopt : GccAsmOperandsopt
    GccAsmStringExpression : GccAsmOperandsopt : GccAsmOperandsopt : GccAsmClobbersopt

GccGotoAsmInstruction:
    GccAsmStringExpression : : GccAsmOperandsopt : GccAsmClobbersopt : GccAsmGotoLabelsopt

GccAsmStringExpression:
    StringLiteral
    ( ConditionalExpression )

GccAsmOperands:
    GccSymbolicNameopt GccAsmStringExpression ( AssignExpression )
    GccSymbolicNameopt GccAsmStringExpression ( AssignExpression ) , GccAsmOperands

GccSymbolicName:
    [ Identifier ]

GccAsmClobbers:
    GccAsmStringExpression
    GccAsmStringExpression , GccAsmClobbers

GccAsmGotoLabels:
    Identifier
    Identifier , GccAsmGotoLabels
```

## Application Binary Interface

``` bnf
MangledName:
    _D QualifiedName Type
    _D QualifiedName Z        // Internal
```

``` bnf
QualifiedName:
    SymbolFunctionName
    SymbolFunctionName QualifiedName

SymbolFunctionName:
    SymbolName
    SymbolName TypeFunctionNoReturn
    SymbolName M TypeModifiersopt TypeFunctionNoReturn
```

``` bnf
SymbolName:
    LName
    TemplateInstanceName
    IdentifierBackRef
    0                         // anonymous symbols
```

``` bnf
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

``` bnf
TemplateArgX:
    T Type
    V Type Value
    S QualifiedName
    X Number ExternallyMangledName
```

``` bnf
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

``` bnf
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

``` bnf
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

``` bnf
TypeBackRef:
    Q NumberBackRef

IdentifierBackRef:
    Q NumberBackRef

NumberBackRef:
    lower-case-letter
    upper-case-letter NumberBackRef
```

``` bnf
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

``` bnf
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

## ImportC

``` bnf
EnumDeclaration:
    enum Identifier : EnumBaseType EnumBody

EnumBaseType:
    Type
```

## Editions

``` bnf
Edition:
    DecimalInteger
```
