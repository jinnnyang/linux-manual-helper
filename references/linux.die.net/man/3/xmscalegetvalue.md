---
title: xmscalegetvalue(3) - Linux man page
source: "https://linux.die.net/man/3/xmscalegetvalue"
---

# xmscalegetvalue(3) - Linux man page

## Name

**XmScaleGetValue** - A Scale function that returns the current slider position

## Synopsis

```
#include <Xm/Scale.h>
 void XmScaleGetValue (
 Widget widget ,
 int * value_return );
```

## Description

**XmScaleGetValue** returns the current slider position value displayed in the scale.

*widget*

Specifies the Scale widget ID
*value_return*
: Returns the current slider position value

For a complete definition of Scale and its associated resources, see **[xmscale](https://linux.die.net/man/3/xmscale)** (3).

## Related

**[xmscale](https://linux.die.net/man/3/xmscale)** (3).