---
title: "assert_perror(3): test errnum/abort - Linux man page"
source: "https://linux.die.net/man/3/assert_perror"
---

# assert_perror(3) - Linux man page

## Name

assert_perror - test errnum and abort

## Synopsis

```
#define _GNU_SOURCE         /* See  feature_test_macros (7) */#include <assert.h>
void assert_perror(int errnum);
```

## Description

If the macro **NDEBUG** was defined at the moment *<[assert.h](https://linux.die.net/include/assert.h)>* was last included, the macro **assert_perror** () generates no code, and hence does nothing at all. Otherwise, the macro **assert_perror** () prints an error message to standard error and terminates the program by calling ***[abort](https://linux.die.net/man/3/abort)** (3)* if *errnum* is nonzero. The message contains the filename, function name and line number of the macro call, and the output of *strerror(errnum)* .

## Return Value

No value is returned.

## Conforming to

This is a GNU extension.

## Bugs

The purpose of the assert macros is to help the programmer find bugs in his program, things that cannot happen unless there was a coding mistake. However, with system or library calls the situation is rather different, and error returns can happen, and will happen, and should be tested for. Not by an assert, where the test goes away when **NDEBUG** is defined, but by proper error handling code. Never use this macro.

## See Also

***[abort](https://linux.die.net/man/3/abort)** (3)* , ***[assert](https://linux.die.net/man/3/assert)** (3)* , ***[exit](https://linux.die.net/man/3/exit)** (3)* , ***[strerror](https://linux.die.net/man/3/strerror)** (3)*