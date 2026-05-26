---
title: "mq_getsetattr(2): get/set message queue attribs - Linux man page"
source: "https://linux.die.net/man/2/mq_getsetattr"
---

# mq_getsetattr(2) - Linux man page

## Name

mq_getsetattr - get/set message queue attributes

## Synopsis

```
#include <sys/types.h>#include <mqueue.h>
int mq_getsetattr(mqd_t mqdes, struct mq_attr *newattr,
 struct mq_attr *oldattr);
```

*Note* : There is no glibc wrapper for this system call; see NOTES.

## Description

Do not use this system call.

This is the low-level system call used to implement ***[mq_getattr](https://linux.die.net/man/3/mq_getattr)** (3)* and ***[mq_setattr](https://linux.die.net/man/3/mq_setattr)** (3)* . For an explanation of how this system call operates, see the description of ***[mq_setattr](https://linux.die.net/man/3/mq_setattr)** (3)* .

## Conforming to

This interface is nonstandard; avoid its use.

## Notes

Glibc does not provide a wrapper for this system call; call it using ***[syscall](https://linux.die.net/man/2/syscall)** (2)* . (Actually, never call it unless you are writing a C library!)

## See Also

***[mq_getattr](https://linux.die.net/man/3/mq_getattr)** (3)* , ***[mq_overview](https://linux.die.net/man/7/mq_overview)** (7)*