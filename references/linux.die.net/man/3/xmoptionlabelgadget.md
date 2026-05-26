---
title: xmoptionlabelgadget(3) - Linux man page
source: "https://linux.die.net/man/3/xmoptionlabelgadget"
---

# xmoptionlabelgadget(3) - Linux man page

## Name

**XmOptionLabelGadget** - A RowColumn function that obtains the widget ID for the LabelGadget in an OptionMenu

## Synopsis

```
#include <Xm/RowColumn.h>
 Widget XmOptionLabelGadget (
 Widget option_menu );
```

## Description

**XmOptionLabelGadget** provides the application with the means for obtaining the widget ID for the internally created LabelGadget. Once the application has obtained the widget ID, it can adjust the visuals for the LabelGadget, if desired.

*option_menu*
: Specifies the OptionMenu widget ID

When an application creates an instance of the OptionMenu widget, the widget creates two internal gadgets. One is a LabelGadget that is used to display RowColumn's **XmNlabelString** resource. The other is a CascadeButtonGadget that displays the current selection and provides the means for posting the OptionMenu's submenu.

The user can specify resources in a resource file for the automatically created widgets and gadgets of an OptionMenu. The following list identifies the names of these widgets (or gadgets) and the associated OptionMenu areas.
Option Menu Label Gadget
: **OptionLabel**

Option Menu Cascade Button
: **OptionButton**

For a complete definition of RowColumn and its associated resources, see **[xmrowcolumn](https://linux.die.net/man/3/xmrowcolumn)** (3).

## Return

Returns the widget ID for the internal label.

## Related

**[xmcreateoptionmenu](https://linux.die.net/man/3/xmcreateoptionmenu)** (3), **[xmlabelgadget](https://linux.die.net/man/3/xmlabelgadget)** (3), **[xmoptionbuttongadget](https://linux.die.net/man/3/xmoptionbuttongadget)** (3), and **[xmrowcolumn](https://linux.die.net/man/3/xmrowcolumn)** (3).