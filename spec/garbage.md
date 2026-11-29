# Garbage Collection

## Overview

D provides garbage collection as the default memory management mechanism. Objects are allocated automatically, and the GC periodically reclaims unused memory.

**Benefits:**
- No dangling references to freed memory
- No memory leaks from forgotten deallocations
- Faster development (no manual deallocation code)
- Often faster execution (no reference counting overhead)
- No stack unwinding complexity for destructors

**Downsides:**
- Unpredictable pause times when collection occurs
- All threads halted during collection
- Cannot guarantee bounded collection time
- May retain memory longer than explicit deallocation

## How the GC Works

The garbage collector operates by:

1. Stopping all threads except the allocating thread
2. Hijacking the current thread for GC work
3. Scanning root memory ranges for pointers to GC memory
4. Recursively scanning reachable objects
5. Freeing unreachable memory without destructors
6. Queueing unreachable memory with destructors
7. Resuming all threads
8. Running destructors for queued memory
9. Freeing remaining unreachable memory
10. Returning control to the allocating thread

## Root Scanning Areas

The GC looks for pointers in:

1. Static data segment
2. Stacks and register contents of each thread
3. Thread-local storage (TLS) areas
4. Roots added via `GC.addRoot()` or `GC.addRange()`

If a pointer exists only outside these areas, the GC will miss it and free the object.

**Solutions to prevent premature collection:**
- Keep a pointer in a scanned area (static, stack, TLS)
- Register the pointer location with `GC.addRoot()` or `GC.addRange()`
- Use non-GC allocation (malloc/free, custom allocator)

## GC Pointer Restrictions

For garbage-collected pointers:

**Allowed:**
- Use unions to share storage with pointers
- Interior pointers are sufficient (don't need start pointer)

```d
char[] p = new char[10];
char[] q = p[3..6];  // q alone keeps the object alive
```

**Not allowed:**
- Pointer arithmetic on GC pointers
- Casting GC pointers to integers
- Taking address of stack-allocated objects and storing globally

## GC Operations

The following operations may trigger GC allocation:

- `new` expressions
- Array appending (`~=`)
- Array concatenation (`~`)
- Array literals
- String operations that create new strings
- Associative array operations
- Exception throwing
- Some runtime library functions

## GC Control via core.memory

```d
import core.memory;

// Manual collection
GC.collect();

// Pause/resume GC
GC.disable();
// ... code that must not trigger GC ...
GC.enable();

// Add/remove root ranges
GC.addRange(ptr, size);
GC.removeRange(ptr);

// Query GC stats
GC.getStats();

// Finalize objects
GC.fullCollect();
```

## Avoiding GC Allocations

### Stack Allocation
Use `scope` to ensure objects are stack-allocated:
```d
void foo() {
    scope obj = new MyClass();  // destroyed at end of scope
}
```

### Manual Memory Management
Use C's malloc/free:
```d
import core.stdc.stdlib : malloc, free;

void* ptr = malloc(1024);
// ... use ptr ...
free(ptr);
```

### Custom Allocators
Implement custom allocators for specific use cases:
```d
class MyAllocator : GarbageCollector {
    override void* allocate(size_t size, uint alignment, out size_t bytesAllocated) {
        // custom allocation logic
    }
    
    override void deallocate(void* p, size_t size) {
        // custom deallocation logic
    }
}
```

### No-GC Mode
Compile with `-nogc` to prevent GC allocations:
```bash
dmd -nogc myapp.d
```

This prevents GC allocation in code but doesn't disable the GC entirely.

## Best Practices

1. **Set references to null** when no longer needed to help GC reclaim memory:
   ```d
   largeObject = null;  // allows GC to collect
   ```

2. **Use `scope`** for temporary objects to avoid GC allocation:
   ```d
   scope temp = new TemporaryObject();
   ```

3. **Avoid GC in real-time code** by using manual allocation or pre-allocated pools

4. **Use `-nogc`** for code that must not trigger GC (e.g., interrupt handlers)

5. **Register external roots** when storing GC pointers in non-standard locations:
   ```d
   GC.addRange(&myExternalPointer, size_t.sizeof);
   ```

6. **Consider arena/pool allocators** for high-performance scenarios with many short-lived objects

7. **Be aware of GC triggers** in performance-critical code paths

## Thread Safety

The GC is thread-safe. Each thread has its own allocation cache, and collections are coordinated across threads.

## Finalization

Objects with destructors are not immediately freed. They are queued and destructors run after the collection completes but before threads resume.

```d
class MyClass {
    ~this() {
        // destructor runs during GC finalization
    }
}
```

**Note:** Destructors run on a single thread and may run much later than object becomes unreachable.
