---
title: xmgetcolorcalculation(3) - Linux man page
source: "https://linux.die.net/man/3/xmgetcolorcalculation"
---

# xmgetcolorcalculation(3) - Linux man page

## Name

**XmGetColorCalculation** - A function to get the procedure used for default color calculation

## Synopsis

```
#include <Xm/Xm.h>
 XmColorProc XmGetColorCalculation ( void )
```

## Description

**XmGetColorCalculation** returns the procedure being used to calculate default colors.

For a description of **XmColorProc** , see **[xmsetcolorcalculation](https://linux.die.net/man/3/xmsetcolorcalculation)** (3).

## Return

Returns the procedure used for default color calculation.

## Related

**[xmchangecolor](https://linux.die.net/man/3/xmchangecolor)** (3), **[xmgetcolors](https://linux.die.net/man/3/xmgetcolors)** (3), and **[xmsetcolorcalculation](https://linux.die.net/man/3/xmsetcolorcalculation)** (3).