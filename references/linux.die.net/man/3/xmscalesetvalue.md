---
title: xmscalesetvalue(3) - Linux man page
source: "https://linux.die.net/man/3/xmscalesetvalue"
---

# xmscalesetvalue(3) - Linux man page

## Name

**XmScaleSetValue** - A Scale function that sets a slider value

## Synopsis

```
#include <Xm/Scale.h>
 void XmScaleSetValue (
 Widget widget ,
 int value );
```

## Description

**XmScaleSetValue** sets the slider *value* within the Scale widget.

*widget*

Specifies the Scale widget ID.

*value*

Specifies the slider position along the scale. This sets the **XmNvalue** resource.
For a complete definition of Scale and its associated resources, see **[xmscale](https://linux.die.net/man/3/xmscale)** (3).

## Related

**[xmscale](https://linux.die.net/man/3/xmscale)** (3).