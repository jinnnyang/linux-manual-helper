---
title: "getcontext(2): get/set user context - Linux man page"
source: "https://linux.die.net/man/2/getcontext"
---

# getcontext(2) - Linux man page

## Name

getcontext, setcontext - get or set the user context

## Synopsis

**#include <[ucontext.h](https://linux.die.net/include/ucontext.h)>**

**int getcontext(ucontext_t *** *ucp* **);  
int setcontext(const ucontext_t *** *ucp* **);**

## Description

In a System V-like environment, one has the two types *mcontext_t* and *ucontext_t* defined in *<[ucontext.h](https://linux.die.net/include/ucontext.h)>* and the four functions **getcontext** (), **setcontext** (), **[makecontext](https://linux.die.net/man/3/makecontext)** (3) and **[swapcontext](https://linux.die.net/man/3/swapcontext)** (3) that allow user-level context switching between multiple threads of control within a process.

The *mcontext_t* type is machine-dependent and opaque. The *ucontext_t* type is a structure that has at least the following fields:

: 
  ```
  typedef struct ucontext {
      struct ucontext *uc_link;
      sigset_t         uc_sigmask;
      stack_t          uc_stack;
      mcontext_t       uc_mcontext;
      ...
  } ucontext_t;
  ```

with *sigset_t* and *stack_t* defined in *<[signal.h](https://linux.die.net/include/signal.h)>* . Here *uc_link* points to the context that will be resumed when the current context terminates (in case the current context was created using **[makecontext](https://linux.die.net/man/3/makecontext)** (3)), *uc_sigmask* is the set of signals blocked in this context (see **[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2)), *uc_stack* is the stack used by this context (see **[sigaltstack](https://linux.die.net/man/2/sigaltstack)** (2)), and *uc_mcontext* is the machine-specific representation of the saved context, that includes the calling thread's machine registers.

The function **getcontext** () initializes the structure pointed at by *ucp* to the currently active context.

The function **setcontext** () restores the user context pointed at by *ucp* . A successful call does not return. The context should have been obtained by a call of **getcontext** (), or **[makecontext](https://linux.die.net/man/3/makecontext)** (3), or passed as third argument to a signal handler.

If the context was obtained by a call of **getcontext** (), program execution continues as if this call just returned.

If the context was obtained by a call of **[makecontext](https://linux.die.net/man/3/makecontext)** (3), program execution continues by a call to the function *func* specified as the second argument of that call to **[makecontext](https://linux.die.net/man/3/makecontext)** (3). When the function *func* returns, we continue with the *uc_link* member of the structure *ucp* specified as the first argument of that call to **[makecontext](https://linux.die.net/man/3/makecontext)** (3). When this member is NULL, the thread exits.

If the context was obtained by a call to a signal handler, then old standard text says that "program execution continues with the program instruction following the instruction interrupted by the signal". However, this sentence was removed in SUSv2, and the present verdict is "the result is unspecified".

## Return Value

When successful, **getcontext** () returns 0 and **setcontext** () does not return. On error, both return -1 and set *errno* appropriately.

## Errors

None defined.

## Conforming To

SUSv2, POSIX.1-2001. POSIX.1-2008 removes the specification of **getcontext** (), citing portability issues, and recommending that applications be rewritten to use POSIX threads instead.

## Notes

The earliest incarnation of this mechanism was the **[setjmp](https://linux.die.net/man/3/setjmp)** (3)/ **[longjmp](https://linux.die.net/man/3/longjmp)** (3) mechanism. Since that does not define the handling of the signal context, the next stage was the **[sigsetjmp](https://linux.die.net/man/3/sigsetjmp)** (3)/ **[siglongjmp](https://linux.die.net/man/3/siglongjmp)** (3) pair. The present mechanism gives much more control. On the other hand, there is no easy way to detect whether a return from **getcontext** () is from the first call, or via a **setcontext** () call. The user has to invent her own bookkeeping device, and a register variable won't do since registers are restored.

When a signal occurs, the current user context is saved and a new context is created by the kernel for the signal handler. Do not leave the handler using **[longjmp](https://linux.die.net/man/3/longjmp)** (3): it is undefined what would happen with contexts. Use **[siglongjmp](https://linux.die.net/man/3/siglongjmp)** (3) or **setcontext** () instead.

## See Also

**[sigaction](https://linux.die.net/man/2/sigaction)** (2), **[sigaltstack](https://linux.die.net/man/2/sigaltstack)** (2), **[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2), **[longjmp](https://linux.die.net/man/3/longjmp)** (3), **[makecontext](https://linux.die.net/man/3/makecontext)** (3), **[sigsetjmp](https://linux.die.net/man/3/sigsetjmp)** (3)

## Referenced By

**[pth](https://linux.die.net/man/3/pth)** (3), **[swapcontext](https://linux.die.net/man/2/swapcontext)** (2)