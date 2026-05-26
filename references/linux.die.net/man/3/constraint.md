---
title: "constraint(3): Constraint widget class - Linux man page"
source: "https://linux.die.net/man/3/constraint"
---

# constraint(3) - Linux man page

## Name

**Constraint** - The Constraint widget class

## Synopsis

```
#include <Xm/Xm.h>
```

## Description

Constraint widgets maintain additional state data for each child. For example, client-defined constraints on the child's geometry may be specified.

When a constrained composite widget defines constraint resources, all of that widget's children inherit all of those resources as their own. These constraint resources are set and read just the same as any other resources defined for the child. This resource inheritance extends exactly one generation down, which means only the first-generation children of a constrained composite widget inherit the parent widget's constraint resources.

Because constraint resources are defined by the parent widgets and not the children, the child widgets never directly use the constraint resource data. Instead, the parents use constraint resource data to attach child-specific data to children.

**Classes**

Constraint inherits behavior and resources from **Composite** and **Core** .

The class pointer is **constraintWidgetClass** .

The class name is **Constraint** .

**New Resources**

Constraint defines no new resources.

**Inherited Resources**

Constraint inherits behavior and resources from **Composite** and **Core** . The following table defines a set of widget resources used by the programmer to specify data. The programmer can also set the resource values for the inherited classes to set attributes for this widget. To reference a resource by name or by class in a **.Xdefaults** file, remove the **XmN** or **XmC** prefix and use the remaining letters. To specify one of the defined values for a resource in a **.Xdefaults** file, remove the **Xm** prefix and use the remaining letters (in either lowercase or uppercase, but include any underscores between words). The codes in the access column indicate if the given resource can be set at creation time (C), set by using **XtSetValues** (S), retrieved by using **XtGetValues** (G), or is not applicable (N/A).

**Translations**

There are no translations for Constraint.

## Related

**[composite](https://linux.die.net/man/3/composite)** (3) and **[core](https://linux.die.net/man/3/core)** (3).

## Referenced By

**[lesstif](https://linux.die.net/man/1/lesstif)** (1), **[xmbulletinboard](https://linux.die.net/man/3/xmbulletinboard)** (3), **[xmbuttonbox](https://linux.die.net/man/3/xmbuttonbox)** (3), **[xmcommand](https://linux.die.net/man/3/xmcommand)** (3), **[xmcontainer](https://linux.die.net/man/3/xmcontainer)** (3), **[xmdrawingarea](https://linux.die.net/man/3/xmdrawingarea)** (3), **[xmfileselectionbox](https://linux.die.net/man/3/xmfileselectionbox)** (3), **[xmform](https://linux.die.net/man/3/xmform)** (3), **[xmframe](https://linux.die.net/man/3/xmframe)** (3), **[xmhierarchy](https://linux.die.net/man/3/xmhierarchy)** (3), **[xmiconbox](https://linux.die.net/man/3/xmiconbox)** (3), **[xmmainwindow](https://linux.die.net/man/3/xmmainwindow)** (3), **[xmmanager](https://linux.die.net/man/3/xmmanager)** (3), **[xmmessagebox](https://linux.die.net/man/3/xmmessagebox)** (3), **[xmmultilist](https://linux.die.net/man/3/xmmultilist)** (3), **[xmnotebook](https://linux.die.net/man/3/xmnotebook)** (3), **[xmoutline](https://linux.die.net/man/3/xmoutline)** (3), **[xmpaned](https://linux.die.net/man/3/xmpaned)** (3), **[xmpanedwindow](https://linux.die.net/man/3/xmpanedwindow)** (3), **[xmrowcolumn](https://linux.die.net/man/3/xmrowcolumn)** (3), **[xmscale](https://linux.die.net/man/3/xmscale)** (3), **[xmscrolledwindow](https://linux.die.net/man/3/xmscrolledwindow)** (3), **[xmselectionbox](https://linux.die.net/man/3/xmselectionbox)** (3), **[xmspinbox](https://linux.die.net/man/3/xmspinbox)** (3), **[xmtabstack](https://linux.die.net/man/3/xmtabstack)** (3)