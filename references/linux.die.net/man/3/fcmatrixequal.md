---
title: "fcmatrixequal(3): Compare two matrices - Linux man page"
source: "https://linux.die.net/man/3/fcmatrixequal"
---

# fcmatrixequal(3) - Linux man page

## Name

FcMatrixEqual - Compare two matrices

## Synopsis

```
#include <fontconfig.h>

void FcMatrixEqual(const FcMatrix *  matrix1  );
(const FcMatrix *  matrix2  );
 .fi
```

## Description

**FcMatrixEqual** compares *matrix1* and *matrix2* returning FcTrue when they are equal and FcFalse when they are not.

## Version

Fontconfig version 2.8.0