---
title: xmtogglebuttonsetvalue(3) - Linux man page
source: "https://linux.die.net/man/3/xmtogglebuttonsetvalue"
---

# xmtogglebuttonsetvalue(3) - Linux man page

## Name

**XmToggleButtonSetValue** - A ToggleButton function that sets or changes the current state

## Synopsis

```
#include <Xm/ToggleB.h>
 void XmToggleButtonSetValue (
 Widget widget ,
 XmToggleButtonState state ,
 Boolean notify );
```

## Description

**XmToggleButtonSetValue** sets or changes the ToggleButton's current state.

*widget*

Specifies the ToggleButton widget ID.

*state*

Specifies whether the ToggleButton state is selected or unselected. If the value is True, the button state is selected; if it is False, the button state is unselected, if it is **XmINDETERMINATE** , the button state is neither.

*notify*

Indicates whether **XmNvalueChangedCallback** is called; it can be either True or False. The **XmNvalueChangedCallback** is only called when this function changes the state of the ToggleButton. When this argument is True and the ToggleButton is a child of a RowColumn widget whose **XmNradioBehavior** is True, setting the ToggleButton causes other ToggleButton and ToggleButtonGadget children of the RowColumn to be unselected.
For a complete definition of ToggleButton and its associated resources, see **[xmtogglebutton](https://linux.die.net/man/3/xmtogglebutton)** (3).

## Related

**[xmtogglebutton](https://linux.die.net/man/3/xmtogglebutton)** (3).