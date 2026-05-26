---
title: xmtextenableredisplay(3) - Linux man page
source: "https://linux.die.net/man/3/xmtextenableredisplay"
---

# xmtextenableredisplay(3) - Linux man page

## Name

**XmTextEnableRedisplay** - A Text function that forces the visual update of a Text widget

## Synopsis

```
#include <Xm/Text.h>
 void XmTextEnableRedisplay (
 Widget widget );
```

## Description

**XmTextEnableRedisplay** is used in conjunction with **XmTextDisableRedisplay** , which suppresses visual update of the Text widget. When **XmTextEnableRedisplay** is called, it determines if any visual attributes have been set or modified for the specified widget since **XmTextDisableRedisplay** was called. If so, it forces the widget to update its visual display for all of the intervening changes. Any subsequent changes that affect visual appearance cause the widget to update its visual display. This function also causes the insertion cursor, which is not shown while redisplay is disabled, to be restored.

*widget*

Specifies the Text widget ID

## Related

**[xmtextdisableredisplay](https://linux.die.net/man/3/xmtextdisableredisplay)** (3).

## Referenced By

**[xmtext](https://linux.die.net/man/3/xmtext)** (3)