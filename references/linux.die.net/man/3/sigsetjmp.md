---
title: sigsetjmp(3) - Linux man page
source: "https://linux.die.net/man/3/sigsetjmp"
---

# sigsetjmp(3) - Linux man page

## Name

setjmp, sigsetjmp - save stack context for nonlocal goto

## Synopsis

**#include <[setjmp.h](https://linux.die.net/include/setjmp.h)>**

```
int setjmp(jmp_buf   env  );

int sigsetjmp(sigjmp_buf   env  , int   savesigs  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**setjmp** (): see NOTES. **  
sigsetjmp** (): _POSIX_C_SOURCE >= 1 || _XOPEN_SOURCE || _POSIX_C_SOURCE

## Description

**setjmp** () and **[longjmp](https://linux.die.net/man/3/longjmp)** (3) are useful for dealing with errors and interrupts encountered in a low-level subroutine of a program. **setjmp** () saves the stack context/environment in *env* for later use by **[longjmp](https://linux.die.net/man/3/longjmp)** (3). The stack context will be invalidated if the function which called **setjmp** () returns.

**sigsetjmp** () is similar to **setjmp** (). If, and only if, *savesigs* is nonzero, the process's current signal mask is saved in *env* and will be restored if a **[siglongjmp](https://linux.die.net/man/3/siglongjmp)** (3) is later performed with this *env* .

## Return Value

**setjmp** () and **sigsetjmp** () return 0 if returning directly, and nonzero when returning from **[longjmp](https://linux.die.net/man/3/longjmp)** (3) or **[siglongjmp](https://linux.die.net/man/3/siglongjmp)** (3) using the saved context.

## Conforming To

C89, C99, and POSIX.1-2001 specify **setjmp** (). POSIX.1-2001 specifies **sigsetjmp** ().

## Notes

POSIX does not specify whether **setjmp** () will save the signal mask. In System V it will not. In 4.3BSD it will, and there is a function **_setjmp** that will not. By default, Linux/glibc follows the System V behavior, but the BSD behavior is provided if the **_BSD_SOURCE** feature test macro is defined and none of **_POSIX_SOURCE** , **_POSIX_C_SOURCE** , **_XOPEN_SOURCE** , **_XOPEN_SOURCE_EXTENDED** , **_GNU_SOURCE** , or **_SVID_SOURCE** is defined.

If you want to portably save and restore signal masks, use **sigsetjmp** () and **[siglongjmp](https://linux.die.net/man/3/siglongjmp)** (3).

**setjmp** () and **sigsetjmp** () make programs hard to understand and maintain. If possible an alternative should be used.

## See Also

**[longjmp](https://linux.die.net/man/3/longjmp)** (3), **[siglongjmp](https://linux.die.net/man/3/siglongjmp)** (3)

## Referenced By

**[pth](https://linux.die.net/man/3/pth)** (3), **[pthread_cleanup_push](https://linux.die.net/man/3/pthread_cleanup_push)** (3), **[setcontext](https://linux.die.net/man/2/setcontext)** (2), **[sigaltstack](https://linux.die.net/man/2/sigaltstack)** (2), **[swapcontext](https://linux.die.net/man/3/swapcontext)** (3)