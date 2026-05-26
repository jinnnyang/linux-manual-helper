---
title: xmtextfieldseteditable(3) - Linux man page
source: "https://linux.die.net/man/3/xmtextfieldseteditable"
---

# xmtextfieldseteditable(3) - Linux man page

## Name

**XmTextFieldSetEditable** - A TextField function that sets the edit permission

## Synopsis

```
#include <Xm/TextF.h>
 void XmTextFieldSetEditable (
 Widget widget ,
 Boolean editable );
```

## Description

**XmTextFieldSetEditable** sets the edit permission state of the TextField widget. When set to True, the text string can be edited.

*widget*

Specifies the TextField widget ID

*editable*

Specifies a Boolean value that when True allows text string edits
For a complete definition of TextField and its associated resources, see **[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3).

## Related

**[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3).