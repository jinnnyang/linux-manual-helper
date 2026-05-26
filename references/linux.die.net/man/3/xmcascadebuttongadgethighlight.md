---
title: xmcascadebuttongadgethighlight(3) - Linux man page
source: "https://linux.die.net/man/3/xmcascadebuttongadgethighlight"
---

# xmcascadebuttongadgethighlight(3) - Linux man page

## Name

**XmCascadeButtonGadgetHighlight** - A CascadeButtonGadget function that sets the highlight state

## Synopsis

```
#include <Xm/CascadeBG.h>
 void XmCascadeButtonGadgetHighlight (
 Widget cascadeButtonGadget ,
 Boolean highlight );
```

## Description

**XmCascadeButtonGadgetHighlight** either draws or erases the shadow highlight around the CascadeButtonGadget.

*cascadeButtonGadget*
: Specifies the CascadeButtonGadget to be highlighted or unhighlighted

*highlight*

Specifies whether to highlight (True) or to unhighlight (False)
For a complete definition of CascadeButtonGadget and its associated resources, see **[xmcascadebuttongadget](https://linux.die.net/man/3/xmcascadebuttongadget)** (3).

## Related

**[xmcascadebutton](https://linux.die.net/man/3/xmcascadebutton)** (3), **[xmcascadebuttongadget](https://linux.die.net/man/3/xmcascadebuttongadget)** (3), and **[xmcascadebuttonhighlight](https://linux.die.net/man/3/xmcascadebuttonhighlight)** (3).