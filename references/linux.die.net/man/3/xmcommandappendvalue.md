---
title: xmcommandappendvalue(3) - Linux man page
source: "https://linux.die.net/man/3/xmcommandappendvalue"
---

# xmcommandappendvalue(3) - Linux man page

## Name

**XmCommandAppendValue** - A Command function that appends the passed XmString to the end of the string displayed in the command area of the widget

## Synopsis

```
#include <Xm/Command.h>
 void XmCommandAppendValue (
 Widget widget ,
 XmString command );
```

## Description

**XmCommandAppendValue** appends the passed **XmString** to the end of the string displayed in the command area of the Command widget.

*widget*

Specifies the Command widget ID

*command*

Specifies the passed **XmString**
For a complete definition of Command and its associated resources, see **[xmcommand](https://linux.die.net/man/3/xmcommand)** (3).

## Related

**[xmcommand](https://linux.die.net/man/3/xmcommand)** (3).