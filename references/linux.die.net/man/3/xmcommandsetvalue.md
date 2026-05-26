---
title: xmcommandsetvalue(3) - Linux man page
source: "https://linux.die.net/man/3/xmcommandsetvalue"
---

# xmcommandsetvalue(3) - Linux man page

## Name

**XmCommandSetValue** - A Command function that replaces a displayed string

## Synopsis

```
#include <Xm/Command.h>
 void XmCommandSetValue (
 Widget widget ,
 XmString command );
```

## Description

**XmCommandSetValue** replaces the string displayed in the command area of the Command widget with the passed **XmString** .

*widget*

Specifies the Command widget ID

*command*

Specifies the passed **XmString**
For a complete definition of Command and its associated resources, see **[xmcommand](https://linux.die.net/man/3/xmcommand)** (3).

## Related

**[xmcommand](https://linux.die.net/man/3/xmcommand)** (3).