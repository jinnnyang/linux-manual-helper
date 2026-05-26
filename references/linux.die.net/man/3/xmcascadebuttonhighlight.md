---
title: xmcascadebuttonhighlight(3) - Linux man page
source: "https://linux.die.net/man/3/xmcascadebuttonhighlight"
---

# xmcascadebuttonhighlight(3) - Linux man page

## Name

**XmCascadeButtonHighlight** - A CascadeButton and CascadeButtonGadget function that sets the highlight state

## Synopsis

```
#include <Xm/CascadeB.h>
#include <Xm/CascadeBG.h>
 void XmCascadeButtonHighlight (
 Widget cascadeButton ,
 Boolean highlight );
```

## Description

**XmCascadeButtonHighlight** either draws or erases the shadow highlight around the CascadeButton or the CascadeButtonGadget.

*cascadeButton*
: Specifies the CascadeButton or CascadeButtonGadget to be highlighted or unhighlighted

*highlight*

Specifies whether to highlight (True) or to unhighlight (False)
For a complete definition of CascadeButton or CascadeButtonGadget and their associated resources, see **[xmcascadebutton](https://linux.die.net/man/3/xmcascadebutton)** (3) or **[xmcascadebuttongadget](https://linux.die.net/man/3/xmcascadebuttongadget)** (3).

## Related

**[xmcascadebutton](https://linux.die.net/man/3/xmcascadebutton)** (3), **[xmcascadebuttongadget](https://linux.die.net/man/3/xmcascadebuttongadget)** (3) and **[xmcascadebuttongadgethighlight](https://linux.die.net/man/3/xmcascadebuttongadgethighlight)** (3).