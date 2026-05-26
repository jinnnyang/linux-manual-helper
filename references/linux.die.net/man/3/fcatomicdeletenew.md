---
title: "fcatomicdeletenew(3): delete new file - Linux man page"
source: "https://linux.die.net/man/3/fcatomicdeletenew"
---

# fcatomicdeletenew(3) - Linux man page

## Name

FcAtomicDeleteNew - delete new file

## Synopsis

```
#include <fontconfig.h>

void FcAtomicDeleteNew(FcAtomic *  atomic  );
 .fi
```

## Description

Deletes the new file. Used in error recovery to back out changes.

## Version

Fontconfig version 2.8.0