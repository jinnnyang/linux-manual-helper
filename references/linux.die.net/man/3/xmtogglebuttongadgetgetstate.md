---
title: xmtogglebuttongadgetgetstate(3) - Linux man page
source: "https://linux.die.net/man/3/xmtogglebuttongadgetgetstate"
---

# xmtogglebuttongadgetgetstate(3) - Linux man page

## Name

**XmToggleButtonGadgetGetState** - A ToggleButtonGadget function that obtains the state of a ToggleButtonGadget

## Synopsis

```
#include <Xm/ToggleBG.h>
 Boolean XmToggleButtonGadgetGetState (
 Widget widget );
```

## Description

**XmToggleButtonGadgetGetState** obtains the state of a ToggleButtonGadget.

*widget*

Specifies the ToggleButtonGadget ID
For a complete definition of ToggleButtonGadget and its associated resources, see **[xmtogglebuttongadget](https://linux.die.net/man/3/xmtogglebuttongadget)** (3).

## Return

Returns True if the button is selected and False if the button is unselected.

## Related

**[xmtogglebuttongadget](https://linux.die.net/man/3/xmtogglebuttongadget)** (3).