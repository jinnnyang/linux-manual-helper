---
title: xmtextpastelink(3) - Linux man page
source: "https://linux.die.net/man/3/xmtextpastelink"
---

# xmtextpastelink(3) - Linux man page

## Name

**XmTextPasteLink** - A Text function that inserts a link to the clipboard selection

## Synopsis

```
#include <Xm/Text.h>
 Boolean XmTextPasteLink (
 Widget widget );
```

## Description

**XmTextPasteLink** inserts a link to the clipboard selection at the insertion cursor. This routine calls the widget's **XmNdestinationCallback** procedures with the *selection* member of the **XmDestinationCallbackStruct** set to **CLIPBOARD** and with the *operation* member set to **XmLINK** . The Text widget itself performs no transfers; the **XmNdestinationCallback** procedures are responsible for inserting the link to the clipboard selection and for taking any related actions.

*widget*

Specifies the Text widget ID.
For a complete definition of Text and its associated resources, see **[xmtext](https://linux.die.net/man/3/xmtext)** (3).

## Return

This function returns False if no transfers take place. Otherwise, it returns True.

## Related

**[xmtext](https://linux.die.net/man/3/xmtext)** (3).