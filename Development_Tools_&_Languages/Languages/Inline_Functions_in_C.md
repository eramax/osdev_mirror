---
title: "Inline Functions in C"
date: "25 July 2017, at 20:42."
---

In C you can define inline functions for optimization purposes.
The problem is that the linker will fail (at least with GCC, with an undefined reference error) if no optimization option (e.g. -O2) is given to the compiler.
That is because by default, with no optimization, the compiler doesn't inline functions, and as the compiler doesn't create named references or entry points for their separate code, the linker won't find them.
Here is a possible solution that does not require defining the functions twice, and works for every optimization level. This is done by defining them in the header and declaring them as extern inline in the implementation file.

## Solution 1

**File: example1.h**

```cpp
inline long something(long i)
{
  return i + 2;
}
```

**File: example1.c**

```cpp
#include "example1.h"
extern inline long something(long i);
```markdown
This way, the compiler inlines the function if possible, but additionally allocates a name or reference that points to the specific implementation, in case a call is needed when inlining is not possible.

## Solution 2

**File: example2.h**

```cpp
static inline long something(long i)
{
  return i + 2;
}
```

This is another solution, adding the static keyword.

Retrieved from "<https://wiki.osdev.org/index.php?title=Inline_Functions_in_C&oldid=21003>"
