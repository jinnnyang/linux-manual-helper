---
title: xmtextdisableredisplay(3) - Linux man page
source: "https://linux.die.net/man/3/xmtextdisableredisplay"
---

# xmtextdisableredisplay(3) - Linux man page

## Name

**XmTextDisableRedisplay** - A Text function that temporarily prevents visual update of the Text widget

## Synopsis

```
#include <Xm/Text.h>
 void XmTextDisableRedisplay (
 Widget widget );
```

## Description

**XmTextDisableRedisplay** prevents redisplay of the specified Text widget even though its visual attributes have been modified. The visual appearance of the widget remains unchanged until **XmTextEnableRedisplay** is called, although the insertion cursor is not displayed. This allows an application to make multiple changes to the widget without causing intermediate visual updates.

*widget*

Specifies the Text widget ID

## Related

**[xmtextenableredisplay](https://linux.die.net/man/3/xmtextenableredisplay)** (3).

## Referenced By

**[xmtext](https://linux.die.net/man/3/xmtext)** (3)