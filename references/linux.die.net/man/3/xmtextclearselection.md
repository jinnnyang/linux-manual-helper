---
title: xmtextclearselection(3) - Linux man page
source: "https://linux.die.net/man/3/xmtextclearselection"
---

# xmtextclearselection(3) - Linux man page

## Name

**XmTextClearSelection** - A Text function that clears the primary selection

## Synopsis

```
#include <Xm/Text.h>
 void XmTextClearSelection (
 Widget widget ,
 Time time );
```

## Description

**XmTextClearSelection** clears the primary selection in the Text widget.

*widget*

Specifies the Text widget ID.

*time*

Specifies the server time at which the selection value is desired. This should be the time of the event that triggered this request. One source of a valid time stamp is the function **XtLastTimestampProcessed()** .
For a complete definition of Text and its associated resources, see **[xmtext](https://linux.die.net/man/3/xmtext)** (3).

## Related

**[xmtext](https://linux.die.net/man/3/xmtext)** (3).