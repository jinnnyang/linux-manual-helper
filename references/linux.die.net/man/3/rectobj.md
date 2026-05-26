---
title: "rectobj(3): RectObj widget class - Linux man page"
source: "https://linux.die.net/man/3/rectobj"
---

# rectobj(3) - Linux man page

## Name

**RectObj** - The RectObj widget class

## Synopsis

```
#include <Xm/Xm.h>
```

## Description

RectObj is never instantiated. Its sole purpose is as a supporting superclass for other widget classes.

**Classes**

RectObj inherits behavior and a resource from **Object** .

The class pointer is **rectObjClass** .

The class name is **RectObj** .

**New Resources**

The following table defines a set of widget resources used by the programmer to specify data. The programmer can also set the resource values for the inherited classes to set attributes for this widget. To reference a resource by name or by class in a **.Xdefaults** file, remove the **XmN** or **XmC** prefix and use the remaining letters. To specify one of the defined values for a resource in a **.Xdefaults** file, remove the **Xm** prefix and use the remaining letters (in either lowercase or uppercase, but include any underscores between words). The codes in the access column indicate if the given resource can be set at creation time (C), set by using **XtSetValues** (S), retrieved by using **XtGetValues** (G), or is not applicable (N/A).
**XmNancestorSensitive**
: Specifies whether the immediate parent of the gadget receives input events. Use the function **XtSetSensitive** if you are changing the argument to preserve data integrity (see **XmNsensitive** ). The default is the bitwise AND of the parent's **XmNsensitive** and **XmNancestorSensitive** resources.

**XmNborderWidth**
: Specifies the width of the border placed around the RectObj's rectangular display area.

**XmNheight**

Specifies the inside height (excluding the border) of the RectObj's rectangular display area.
**XmNsensitive**
: Determines whether a RectObj receives input events. If a RectObj is sensitive, the parent dispatches to the gadget all keyboard, mouse button, motion, window enter/leave, and focus events. Insensitive gadgets do not receive these events. Use the function **XtSetSensitive** to change the sensitivity argument. Using **XtSetSensitive** ensures that if a parent widget has **XmNsensitive** set to False, the ancestor-sensitive flag of all its children is appropriately set.

**XmNwidth**

Specifies the inside width (excluding the border) of the RectObj's rectangular display area.

**XmNx**

Specifies the x-coordinate of the upper left outside corner of the RectObj's rectangular display area. The value is relative to the upper left inside corner of the parent window.

**XmNy**

Specifies the y-coordinate of the upper left outside corner of the RectObj's rectangular display area. The value is relative to the upper left inside corner of the parent window.

**Inherited Resources**

RectObj inherits behavior and a resource from **Object** . For a description of this resource, refer to the **Object** reference page.

**Translations**

There are no translations for RectObj.

## Related

**[object](https://linux.die.net/man/3/object)** (3).

## Referenced By

**[core](https://linux.die.net/man/3/core)** (3), **[xmarrowbuttongadget](https://linux.die.net/man/3/xmarrowbuttongadget)** (3), **[xmcascadebuttongadget](https://linux.die.net/man/3/xmcascadebuttongadget)** (3), **[xmgadget](https://linux.die.net/man/3/xmgadget)** (3), **[xmlabelgadget](https://linux.die.net/man/3/xmlabelgadget)** (3), **[xmpushbuttongadget](https://linux.die.net/man/3/xmpushbuttongadget)** (3), **[xmseparatorgadget](https://linux.die.net/man/3/xmseparatorgadget)** (3), **[xmtogglebuttongadget](https://linux.die.net/man/3/xmtogglebuttongadget)** (3)