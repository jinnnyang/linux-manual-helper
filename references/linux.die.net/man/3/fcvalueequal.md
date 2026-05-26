---
title: "fcvalueequal(3): Test two values for equality - Linux man page"
source: "https://linux.die.net/man/3/fcvalueequal"
---

# fcvalueequal(3) - Linux man page

## Name

FcValueEqual - Test two values for equality

## Synopsis

```
#include <fontconfig.h>

FcBool FcValueEqual(FcValue   v_a  );
(FcValue   v_b  );
 .fi
```

## Description

Compares two values. Integers and Doubles are compared as numbers; otherwise the two values have to be the same type to be considered equal. Strings are compared ignoring case.

## Version

Fontconfig version 2.8.0