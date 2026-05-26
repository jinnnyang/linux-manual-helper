---
title: xmcontainerpaste(3) - Linux man page
source: "https://linux.die.net/man/3/xmcontainerpaste"
---

# xmcontainerpaste(3) - Linux man page

## Name

**XmContainerPaste** - Container widget function to insert items from the clipboard

## Synopsis

```
#include <Xm/Container.h>
 Boolean XmContainerPaste (
 Widget container );
```

## Description

**XmContainerPaste** requests data transfer from the clipboard selection to the Container. This routine calls the widget's **XmNdestinationCallback** procedures with the *selection* member of the **XmDestinationCallbackStruct** set to **CLIPBOARD** and with the *operation* member set to **XmCOPY** . The Container widget itself performs no transfers; the **XmNdestinationCallback** procedures are responsible for inserting the clipboard selection and for taking any related actions.

*container*

Specifies the Container widget ID.
For a complete definition of Container and its associated resources, see **[xmcontainer](https://linux.die.net/man/3/xmcontainer)** (3).

## Return

The function returns False if no data transfer takes place. Otherwise, it returns True.

## Related

**[xmcontainer](https://linux.die.net/man/3/xmcontainer)** (3).