---
title: qmacstyle(3) - Linux man page
source: "https://linux.die.net/man/3/qmacstyle"
---

# qmacstyle(3) - Linux man page

## Name

QMacStyle - Implements an Appearance Manager style

## Synopsis

#include <qmacstyle_mac.h>

Inherits QWindowsStyle.

**Public Members**

**QMacStyle** ()
**virtual ~QMacStyle** ()
**enum FocusRectPolicy** { FocusEnabled, FocusDisabled, FocusDefault }
**enum WidgetSizePolicy** { SizeSmall, SizeLarge, SizeNone, SizeDefault }

**Static Public Members**

**void setFocusRectPolicy** ( QWidget * w, FocusRectPolicy policy )
**FocusRectPolicy focusRectPolicy** ( QWidget * w )
**void setWidgetSizePolicy** ( QWidget * w, WidgetSizePolicy policy )
**WidgetSizePolicy widgetSizePolicy** ( QWidget * w )

## Description

The QMacStyle class implements an Appearance Manager style.

This class is implemented as a wrapper to the Apple Appearance Manager. This allows your application to be styled by whatever theme your Macintosh is using. This is done by having primitives in QStyle implemented in terms of what the Macintosh would normally theme (i.e. the Finder).

There are additional issues that should be taken into consideration to make an application compatible with the Aqua Style Guidelines. Some of these issues are outlined below.

Layout - The restrictions on window layout are such that some aspects of layout that are style-dependent cannot be achieved using QLayout. Changes are being considered (and feedback would be appreciated) to make layouts QStyle-able. Some of the restrictions involve horizontal and vertical widget alignment and widget size (covered below).
Widget size - Aqua allows widgets to have specific fixed sizes. Qt does not fully implement this behaviour so as to maintain multiplatform compatibility. As a result some widgets sizes may be inappropriate (and subsequently not rendered correctly by the Appearance Manager).The QWidget::sizeHint() will return the appropriate size for many managed widgets (widgets enumerated in QStyle::ContentsType).
Effects - QMacStyle (in contrast to QAquaStyle) is not emulating (except where Appearance Manager does not provide certain capabilities), for example QPushButton pulsing effects. In this case a near matching emulation has been implemented, but naturally this will not be identical to the similar functionality built into the Appearance Manager. Please report any issues you see in effects or non-standard widgets.
There are other issues that need to be considered in the feel of your application (including the general color scheme to match the Aqua colors). The Guidelines mentioned above will remain current with new advances and design suggestions for Mac OS X.

Note that the functions provided by QMacStyle are reimplementations of QStyle functions; see QStyle for their documentation.

See also Widget Appearance and Style.

**Member Type Documentation**

## QMacStyle::FocusRectPolicy

This type is used to signify a widget's focus rectangle policy.

QMacStyle::FocusEnabled - show a focus rectangle when the widget has focus.
QMacStyle::FocusDisabled - never show a focus rectangle for the widget.
QMacStyle::FocusDefault - show a focus rectangle when the widget has focus and the widget is a QSpinWidget, QDateTimeEdit, QLineEdit, QListBox, QListView, editable QTextEdit, or one of their subclasses.

## QMacStyle::WidgetSizePolicy

QMacStyle::SizeSmall

QMacStyle::SizeLarge
QMacStyle::SizeNone
QMacStyle::SizeDefault

## Member Function Documentation

## QMacStyle::QMacStyle ()

Constructs a QMacStyle object.

## QMacStyle::~QMacStyle () [virtual]

Destructs a QMacStyle object.

## FocusRectPolicy QMacStyle::focusRectPolicy ( QWidget * w ) [static]

Returns the focus rectangle policy for the widget *w* .

The focus rectangle policy can be one of QMacStyle::FocusRectPolicy.

See also setFocusRectPolicy().

## void QMacStyle::setFocusRectPolicy ( QWidget * w, FocusRectPolicy policy ) [static]

Sets the focus rectangle policy of *w* . The *policy* can be one of QMacStyle::FocusRectPolicy.

See also focusRectPolicy().

## void QMacStyle::setWidgetSizePolicy ( QWidget * w, WidgetSizePolicy policy ) [static]

Sets the widget size policy of *w* . The *policy* can be one of QMacStyle::WidgetSizePolicy.

See also widgetSizePolicy().

## WidgetSizePolicy QMacStyle::widgetSizePolicy ( QWidget * w ) [static]

Returns the widget size policy for the widget *w* .

The widget size policy can be one of QMacStyle::WidgetSizePolicy.

See also setWidgetSizePolicy().

## See Also

**[http://doc.trolltech.com/qmacstyle.html](http://doc.trolltech.com/qmacstyle.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qmacstyle.3qt) and the Qt version (3.3.8).