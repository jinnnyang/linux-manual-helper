---
title: xmtextfieldpastelink(3) - Linux man page
source: "https://linux.die.net/man/3/xmtextfieldpastelink"
---

# xmtextfieldpastelink(3) - Linux man page

## Name

**XmTextFieldPasteLink** - A TextField function that inserts a link to the clipboard selection

## Synopsis

```
#include <Xm/TextF.h>
 Boolean XmTextFieldPasteLink (
 Widget widget );
```

## Description

**XmTextFieldPasteLink** inserts a link to the clipboard selection at the insertion cursor. This routine calls the widget's **XmNdestinationCallback** procedures with the *selection* member of the **XmDestinationCallbackStruct** set to **CLIPBOARD** and with the *operation* member set to **XmLINK** . The TextField widget itself performs no transfers; the **XmNdestinationCallback** procedures are responsible for inserting the link to the clipboard selection and for taking any related actions.

*widget*

Specifies the TextField widget ID.
For a complete definition of TextField and its associated resources, see **[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3).

## Return

This function returns False if no transfers take place. Otherwise, it returns True.

## Related

**[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3).