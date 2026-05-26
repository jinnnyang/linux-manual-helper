---
title: xbaecaption(3) - Linux man page
source: "https://linux.die.net/man/3/xbaecaption"
---

# xbaecaption(3) - Linux man page

## Name

XbaeCaption - The Bellcore Application Environment (BAE) XbaeCaption widget class.

## Synopsis

#include <Xbae/Caption.h>

## Description

**XbaeCaption** is a simple manager used to associate a label with its single child. The label may be either an **XmString** or a Pixmap and can be displayed in any one of twelve positions around the edge of the child. **XbaeCaption** performs geometry management so that its size always matches its child's size plus the size of the label and label offset. By using **XbaeCaption** with an **XmFrame** child, groups of related widgets can be labeled in a visually appealing manner. **XbaeCaption** is also useful for associating labels with individual **XmTextFields** .

**Classes**

**XbaeCaption** inherits behavior and resources from the **Core** , **Composite** , **Constraint** and **XmManager** widget classes.  
The class pointer is **xbaeCaptionWidgetClass** .  
The class name is **XbaeCaption** .

**New Resources**

The following table lists the new resources defined by **XbaeCaption** . The codes in the Access column indicate whether the given resource can be set at creation time (C), or set by using XtSetValues (S), or retrieved by using XtGetValues (G).
**XmNfontList**
: Specifies the font of the text used in the caption label. If this value is NULL at initialization, it is initialized by looking up the parent hierarchy of the widget for an ancestor that is a subclass of the **XmBulletinBoard** , **VendorShell** or **XmMenuShell** widget class. If such an ancestor is found, the font list is initialized to the appropriate default font list of the ancestor widget **XmNdefaultFontList for VendorShell** and **XmMenuShell** , **XmNlabelFontList** or **XmNbuttonFontList** for **XmBulletinBoard.** Refer to ****XmFontList** (3X)** for more information on the creation and structure of a font list. This resource is copied.

**XmNlabelAlignment**
: Specifies the alignment of the caption label along the side of the caption child. Must be one of the enumerated **XbaeLabelAlignment** types: **XbaeAlignmentTopOrLeft** , **XbaeAlignmentCenter** , **XbaeAlignmentBottomOrRight** .

**XmNlabelOffset**
: Specifies the offset, in pixels, of the caption label from the caption child. If the offset is negative, then the caption label will overlap the caption child by that many pixels.

**XmNlabelPixmap**
: Specifies the caption label pixmap when **XmNlabelType** is **XmPIXMAP** .

**XmNlabelPosition**
: Specifies on which side of the caption child the caption label should be placed. Must be one of the enumerated **XbaeLabelPosition** types: **XbaePositionLeft** , **XbaePositionRight** , **XbaePositionTop** , **XbaePositionBottom** .

**XmNlabelString**
: Specifies the compound string when the **XmNlabelType is XmSTRING** . If this value is NULL, it is initialized by converting the name of the widget to a compound string. Refer to ****XmString** (3X)** for more information on the creation and structure of compound strings.

**XmNlabelTextAlignment**
: Specifies the text alignment for the caption label. This resource is only useful for multi line caption labels. Valid values are: **XmALIGNMENT_BEGINNING** left alignment causes the left sides of the lines of text to be vertically aligned. **XmALIGNMENT_CENTER** center alignment causes the centers of the lines of text to be vertically aligned. **XmALIGNMENT_END** right alignment causes the right sides of the lines of text to be vertically aligned.

**XmNlabelType**
: Specifies the caption label type. Valid values are: **XmSTRING** - the caption label will display the **XmNlabelString** . **XmPIXMAP** - the caption label will display the **XmNlabelPixmap** .

**Inherited Resources**

The following table lists the resources which **XbaeCaption** inherits from it's superclasses **XmManager** , **Compositeand Core** . For a complete description of each resource, refer to the man page for that superclass. The codes in the "Access" column indicate whether the given resource can be set at creation time (C), or set by using XtSetValues (S), or retrieved by using XtGetValues (G).

**Translations**

**XbaeCaption inherits translations from XmManager** .

**Type Converters**

In addition to the standard type converters registered by Xt and Motif, **XbaeCaption** registers the following additional type converters:
CvtStringToLabelAlignment()
: Converts a String to the enumerated **XbaeLabelAlignment** type. The Strings **TopOrLeft** , **Top** and **Left** are converted to **XbaeAlignmentTopOrLeft** . The String **Center** is converted to **XbaeAlignmentCenter** . The Strings **BottomOrRight** , **Bottom** and **Right** are converted to **XbaeAlignmentBottomOrRight** . This converter allows the **XmNlabelAlignment** resource to be specified in a resource file. The converter is case insensitive.

CvtStringToLabelPosition()
: Converts a String to the enumerated **XbaeLabelPosition** type. The String **Left** is converted to **XbaePositionLeft** . The String **Right** is converted to **XbaePositionRight** . The String **Top is converted to XbaePositionTop** . The String **Bottom is converted to XbaePositionBottom** . This converter allows the **XmNlabelPosition** resource to be specified in a resource file. The converter is case insensitive.

**Public Functions**

The following external entry points to **XbaeCaption** class methods are defined:

**XbaeCreateCaption()**
: 
  *parent*
  
  Specifies the parent widget ID.
  
  *name*
  
  Specifies the name of the created widget
  
  *arglist*
  
  Specifies the argument list
  
  *argcount*
  
  Specifies the number of attribute/value pairs in the argument list (arglist)
: **XbaeCreateCaption()** creates an instance of an XbaeCaption widget and returns the associated widget ID.

**Virtual Bindings**

The bindings for virtual keys are vendor specific. For information about bindings for virtual buttons and keys, see ****VirtualBindings** (3X)** .

## Author

**Andrew Wason,** Bellcore, Piscataway NJ; author  
([aw@bae.bellcore.com](mailto:aw@bae.bellcore.com))

**Andrew Lister**  
([lister@db.com](mailto:lister@db.com))

## Release

This document describes XbaeCaption from Xbae Version 4.9.

## See Also

****Core** (3X), **Composite** (3X), **XmManager** (3X), **XmLabel** (3X)**

## Notice of Limitation

Bellcore, previous and current maintainers of the Xbae widgets (collectively 'authors') provide this information solely to professionals who have the appropriate degree of experience to understand and interpret its contents in accordance with generally accepted engineering or other professional standards and applicable regulations. No recommendations as to products or vendors is made or should be implied.

While the information contained herein has been prepared from sources deemed to be reliable, the authors reserve the right to revise the information without notice, but have no obligation to do so. Unless the recipient has been expressly granted a license by Bellcore under separate applicable written agreement with Bellcore, no license, expressed or implied, is granted under any patents, copyrights or other intellectual property rights. Use of the information is at your discretion and shall not be deemed an inducement by Bellcore to infringe any existing or later-issued patent, copyrights or other intellectual property right.

THE AUTHORS MAKE NO REPRESENTATIONS AND EXTENDS NO WARRANTIES, EXPRESS OR IMPLIED, WITH RESPECT TO THE INFORMATION, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR ANY PARTICULAR PURPOSE, AND THE WARRANTY AGAINST INFRINGEMENT OF PATENTS OR OTHER INTELLECTUAL PROPERTY RIGHTS. THE INFORMATION IS PROVIDED ''AS IS'', AND IN NO EVENT SHALL THE AUTHORS OR ANY OF ITS AFFILIATES BE LIABLE FOR ANY DAMAGES, INCLUDING ANY LOST PROFITS OR OTHER INCIDENTAL OR CONSEQUENTIAL DAMAGES RELATING TO THE INFORMATION.

Copyright 1991 Bellcore. All Rights Reserved. Copyright 1995-99 Andrew Lister All Rights Reserved.  
Copyright 1999-2002 LessTif Developers

The above no warranty extends to all additions and contributions. No contributor shall be held liable; this work is provided ''as is''. If this is a problem for you, then don't use this software.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXXWKk3h6kLXjpoi1BFhg3AAJmSqpNnoBHfXL9ljyiK4NY-xd3KpW8jrdE-t-u4tI-w9843NAngeOzQ4LNFPBz2PsmeyLSyTKKHsKPeN0p-5S7WC8nhCxGhPEUzytwtXJJBgzeXC_QeW0ORJ0pESM3yf0fTpcLfBfqdFHxLLhT7Xf9J-4jMG5O5UBXv83Nupk6C1MH9PEl3rKyxWnj8zvw8J5PNVwaHMtJuGPaMX3RbbiUlCbl2dQoUqnpYrJ4H70GQ5CpZnSHV2BfPLs4WyoLhSPjLE1pdVozmAkxrppajavFpvprh7xPLhkkxAUY6hsQYkYLr8yO7XcwQ3cRHIOikARkVzfT-SrSGxlYhBGSYYtevQWBMxFxiawlqW6W3h1MUfkBg9hL6gFJjstSuYbH5hqM9ZG0Ru-_qfclnGHc95TPEkVYgcuZQom0IFL9UQxQWpqr8Kt-CKCNa0LYFjA4UnGU0ZmODrHb5ZTjJrzhaJSw1rxfxakfqytIwGGGNd0XwlRbptBfWyAso9A1YJxYc3AUXeA9w1cHcolXl-H2CXUxKmILFcCgKVF_7vXRt6I18d69DgGkzJ8OPe9_wg28P0FQSnqrr87lVUpHBbQYOylf-G8WR8uw0voTkW7t_22K_jvPgjUovhaGWiWIoDedeaieGPBAwcgHd06a0zSsub41G_hTnwlX1LcDXlUFEQg-3FJ4gEBzpND5J3WOgKi1c4dbc65b9tpxCzQ2Xl-Sx18WwUWXtlJZ4sDnFmzsAAm9FJbIcPHP0zt-5FdykYFiSemk-YMPaGAkD8oCNEFmLJqWHzz5oVUgpa_UQTxD_Z4fFZjCxEIdgWASFSWnnj6tdlMVdfln57VWLJJdImZIrz5QjLH4h3XiI0zdsFAAPWFwBhPKz95HusspbVGg7m2XYZVsJiadpDTMmlYK3uP9XPLF4fJ4BDAwkW8sc9eGpnaPy72F91enwQXpH8IKURPVzg1PBEOINQ0CzhnK5fDspZAnGEfNiEjhTunvFkeuatFCPZSgtkJAYV91B4EKJsUfs0WFBwLWC9VR05_Hd0yRao6F0836OogsIvKVPw7tb02s5BzVzOz0gyfN0bOqE8E96yX_UclKsuaDlfrEPFw9lSi2ztaHi6uo556NjVpe9SVY2MoNLtx0rK2SjtNZTW3kvWxMuUepVQ8vIbPZeTt4NT1xrLUUJSiWvqNOKYYoO7ekSUQ991ed6n037a9wZ_SWJjDOCbXJ571Bo-qchsrOSrxgtiZGTYbNTZy9fln5ArXWBd8r8tvfj_Bnndhdk6HLGYUTp_KHxTfcr9ei-LcDakBN7B6vbfcvqP6qYss145umwlzdtPfBISPiTyuDNjbHVIuluECrvFFF8M9DkiwkUXjOpxdxLfuziAxUl4TuCMI_TOeMLFjOkx25KipMK1l3EIQIkY2rM0QMkA_Elm02NLwqJUQBNkhM_wIfCPXS8bJ_K4VACQXvezAuCG5berQuuniS-7dXq8raPQnFp1QLdEy6BSwUiN0-kVYKR18veQHixm1Wdfn4-mygNRSKRLXuJ9THOXgiczNO71XT-nr_arJopdnKEgQH1lwqsfNEvKlBFXRdxXsvmb5bZk_dvP9sJyQWKR_3weuJFphwbPJqnMcgXRnfLDjHYZJUeGw3pjDLpSSIWWkqvgFmpXP_-fqmF9Od15HoBTdnySpunWrUc7_-TfU2jgP8ZlhOMajsSiRnmRhB8Y61oY5S1YGg0eNSxVim7DfHVbKWldA3LlNMm6fZh8wwih1lqZq8EwN4XKuEfcdr5nJoVdzjz5QsR_WNEACipjFrLVWHL29XTUDh6UUkiIGRgjoyDlqYvEyIZonlbrNq9GoINJ59FVNF59bbVLuGPlv567Qd5kc7r-IeuxcPEeh36eU35fwdfTXDlh-L-Kxe3SaW49hi_cz16gX8BPNvH4uWOumk2BdFEnXT8bj26v-OSPX_hxeyEqGhwd_ydeptdtNLGnGrSTpPA7ZZk-T11USjZGwL6HO4x0KL2mlSqqIB94fVOztJDkMEYjlhrEeE_CluW4m6dPlFL1-6bfF9LT9n0RkWg_Zfqypl7gUqMRQRCMe73Ur6xJPi9BpGyWVclHo3nN0mDNHEGAHlAWbKN5LmKdpYBnyRzyNKwcgT9pprSQF3BUAldVfQVEfMZJO5QATMxCsQ8wJPclBqAkOC85Ac9-A5bkaiOqIe20Sc0eY9SGvYdWFgZ5pf7a7ylcgxMlhN-4j6j9ELiqkeC_iwD9fYasQmzq8NZbksU8DGZszp2B6ZRdqQL1wDhjpY16s0u3pWnfySe-EsurmySmDtLjVmavEQ179tLGFhzQ1EJD8kDPcdH3cn5M6JJAOPxjE8nneaej8oWchPCfY6olJAc0OrGHM7ywr32Rw-3j2AAk0WAsyi0GMwnv6kfiDlXpSHw0Ok2uwzwF6AY98FpQw0nbWzD8PU_HNOb5Q7ViIcc58NVzfjQXnBKuwktmC7YOH05Z8xD2z33Lc8K0ecDHqA&opi=122715837)Learn moreReplayLearn more