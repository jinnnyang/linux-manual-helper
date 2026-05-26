---
title: xmtextfieldcopy(3) - Linux man page
source: "https://linux.die.net/man/3/xmtextfieldcopy"
---

# xmtextfieldcopy(3) - Linux man page

## Name

**XmTextFieldCopy** - A TextField function that copies the primary selection to the clipboard

## Synopsis

```
#include <Xm/TextF.h>
 Boolean XmTextFieldCopy (
 Widget widget ,
 Time time );
```

## Description

**XmTextFieldCopy** copies the primary selected text to the clipboard.

This routine calls the **XmNconvertCallback** procedures, possibly multiple times, with the *selection* member of the **XmConvertCallbackStruct** set to **CLIPBOARD** and with the *parm* member set to **XmCOPY** .

*widget*

Specifies the TextField widget ID.

*time*

Specifies the time at which the selection value is to be modified. This should be the time of the event that triggered this request.
For a complete definition of TextField and its associated resources, see **[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3).

## Return

This function returns False if the primary selection is NULL, if the *widget* does not own the primary selection, if the function is unable to gain ownership of the clipboard selection, or if no data is placed on the clipboard. Otherwise, it returns True.

## Related

**[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3).