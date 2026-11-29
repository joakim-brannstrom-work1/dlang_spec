# Interfacing to Objective-C

D supports interfacing with Objective-C. It supports protocols, classes, subclasses, instance variables, instance methods and class methods. Platform support might vary between different compilers.

## Objective-C Linkage

All Objective-C classes that should be accessible from within D need to be declared with the `Objective-C` linkage. If the class is declared as `extern` (in addition to `extern (Objective-C)`) it is expected to be defined externally.

```d
import core.attribute : selector;

extern (Objective-C)
extern class NSString
{
    const(char)* UTF8String() @selector("UTF8String");
}
```

The `@selector` attribute indicates which Objective-C selector should be used when calling this method. This attribute needs to be attached to all methods with the `Objective-C` linkage.

## Properties

Whenever needing to bind to Objective-C `@property`, one must be aware that it generates both a getter and setter. The method to get its value (getter) is the same name as the property's name. The method to set its value (setter) starts with the word "set" and then uses the capitalized property name.

```d
import core.attribute : selector;

extern (Objective-C)
extern class MTLRenderPipelineDescriptor : NSObject
{
    NSString label() @selector("label");
    NSString label(NSString) @selector("setLabel:");
}
```

The setter for the property `label` is `setLabel:`.

## Class Inheritance

```d
import core.attribute : selector;

// externally defined
extern (Objective-C)
extern class NSObject
{
    static NSObject alloc() @selector("alloc");
    NSObject init() @selector("init");
}

extern (Objective-C)
class Foo : NSObject
{
    override static Foo alloc() @selector("alloc");
    override Foo init() @selector("init");

    final int bar(int a) @selector("bar:")
    {
        return a;
    }
}

void main()
{
    assert(Foo.alloc.init.bar(3) == 3);
}
```

## Protocols

Objective-C protocols can be declared in D using the `interface` keyword with `extern (Objective-C)`:

```d
extern (Objective-C)
interface NSCopying
{
    id copyWithZone(NSZone zone) @selector("copyWithZone:");
}
```

Classes can adopt protocols:

```d
extern (Objective-C)
class MyClass : NSObject, NSCopying
{
    // ...
}
```

## Blocks

Objective-C blocks can be represented in D using delegates:

```d
extern (Objective-C)
extern class NSArray
{
    void enumerateObjectsUsingBlock(void delegate(id obj, size_t idx, bool* stop)) 
        @selector("enumerateObjectsUsingBlock:");
}
```

## Instance Variables

Instance variables can be declared in Objective-C classes:

```d
extern (Objective-C)
class MyClass : NSObject
{
    int myInt;
    NSString* myString;
}
```

## Usage Example

```d
import core.attribute : selector;

extern (Objective-C)
extern class NSObject
{
    static NSObject alloc() @selector("alloc");
    NSObject init() @selector("init");
    id copy() @selector("copy");
    const(char)* description() @selector("description");
}

extern (Objective-C)
extern class NSString : NSObject
{
    static NSString stringWithFormat(const(char)* format, ...) @selector("stringWithFormat:");
    const(char)* UTF8String() @selector("UTF8String");
}

extern (Objective-C)
extern class NSMutableArray : NSObject
{
    static NSMutableArray array() @selector("array");
    void addObject(id obj) @selector("addObject:");
    id objectAtIndex(size_t idx) @selector("objectAtIndex:");
    size_t count() @selector("count");
}

void main()
{
    auto arr = NSMutableArray.array;
    auto str = NSString.stringWithFormat("Hello, World!");
    arr.addObject(str);
    
    auto obj = arr.objectAtIndex(0);
    writeln("Count: ", arr.count());
}
```

## Best Practices

1. Always use `extern (Objective-C)` linkage for Objective-C classes and interfaces
2. Mark externally defined classes with `extern` keyword
3. Use `@selector` attribute on all methods to specify the Objective-C selector name
4. Follow Objective-C naming conventions for selectors (e.g., `setPropertyName:` for setters)
5. Use delegates to represent Objective-C blocks
6. Use `id` type for generic Objective-C objects
7. Check compiler documentation for platform-specific support
