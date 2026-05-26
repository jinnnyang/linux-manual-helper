---
title: "ssignal(3): software signal facility - Linux man page"
source: "https://linux.die.net/man/3/ssignal"
---

# ssignal(3) - Linux man page

## Name

gsignal, ssignal - software signal facility

## Synopsis

```
#include <signal.h>

typedef void (*sighandler_t)(int);

int gsignal(int   signum  );

sighandler_t ssignal(int   signum  , sighandler_t   action  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**gsignal** (), **ssignal** (): _SVID_SOURCE

## Description

Don't use these functions under Linux. Due to a historical mistake, under Linux these functions are aliases for **[raise](https://linux.die.net/man/3/raise)** (3) and **[signal](https://linux.die.net/man/2/signal)** (2), respectively.

Elsewhere, on System V-like systems, these functions implement software signaling, entirely independent of the classical **[signal](https://linux.die.net/man/2/signal)** (2) and **[kill](https://linux.die.net/man/2/kill)** (2) functions. The function **ssignal** () defines the action to take when the software signal with number *signum* is raised using the function **gsignal** (), and returns the previous such action or **SIG_DFL** . The function **gsignal** () does the following: if no action (or the action **SIG_DFL** ) was specified for *signum* , then it does nothing and returns 0. If the action **SIG_IGN** was specified for *signum* , then it does nothing and returns 1. Otherwise, it resets the action to **SIG_DFL** and calls the action function with argument *signum* , and returns the value returned by that function. The range of possible values *signum* varies (often 1-15 or 1-17).

## Conforming To

These functions are available under AIX, DG/UX, HP-UX, SCO, Solaris, Tru64. They are called obsolete under most of these systems, and are broken under Linux libc and glibc. Some systems also have **gsignal_r** () and **ssignal_r** ().

## See Also

**[kill](https://linux.die.net/man/2/kill)** (2), **[signal](https://linux.die.net/man/2/signal)** (2), **[raise](https://linux.die.net/man/3/raise)** (3)