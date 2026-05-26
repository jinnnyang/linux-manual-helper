---
title: qhideevent(3) - Linux man page
source: "https://linux.die.net/man/3/qhideevent"
---

# qhideevent(3) - Linux man page

## Name

QHideEvent - Event which is sent after a widget is hidden

## Synopsis

#include <qevent.h>

Inherits QEvent.

**Public Members**

**QHideEvent** ()

## Description

The QHideEvent class provides an event which is sent after a widget is hidden.

This event is sent just before QWidget::hide() returns, and also when a top-level window has been hidden (iconified) by the user.

If spontaneous() is TRUE the event originated outside the application, i.e. the user hid the window using the window manager controls, either by iconifying the window or by switching to another virtual desktop where the window isn't visible. The window will become hidden but not withdrawn. If the window was iconified, QWidget::isMinimized() returns TRUE.

See also QShowEvent and Event Classes.

## Member Function Documentation

## QHideEvent::QHideEvent ()

Constructs a QHideEvent.

## See Also

**[http://doc.trolltech.com/qhideevent.html](http://doc.trolltech.com/qhideevent.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qhideevent.3qt) and the Qt version (3.3.8).