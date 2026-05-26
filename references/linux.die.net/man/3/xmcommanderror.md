---
title: xmcommanderror(3) - Linux man page
source: "https://linux.die.net/man/3/xmcommanderror"
---

# xmcommanderror(3) - Linux man page

## Name

**XmCommandError** - A Command function that displays an error message

## Synopsis

```
#include <Xm/Command.h>
 void XmCommandError (
 Widget widget ,
 XmString error );
```

## Description

**XmCommandError** displays an error message in the history area of the Command widget. The **XmString** error is displayed until the next command entered occurs.

*widget*

Specifies the Command widget ID

*error*

Specifies the passed **XmString**
For a complete definition of Command and its associated resources, see **[xmcommand](https://linux.die.net/man/3/xmcommand)** (3).

## Related

**[xmcommand](https://linux.die.net/man/3/xmcommand)** (3).