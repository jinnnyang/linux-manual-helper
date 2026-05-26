---
title: "fcstrsetequal(3): check sets for equality - Linux man page"
source: "https://linux.die.net/man/3/fcstrsetequal"
---

# fcstrsetequal(3) - Linux man page

## Name

FcStrSetEqual - check sets for equality

## Synopsis

```
#include <fontconfig.h>

FcBool FcStrSetEqual(FcStrSet *  set_a  );
(FcStrSet *  set_b  );
 .fi
```

## Description

Returns whether *set_a* contains precisely the same strings as *set_b* . Ordering of strings within the two sets is not considered.

## Version

Fontconfig version 2.8.0