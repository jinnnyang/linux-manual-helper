---
title: qresizeevent(3) - Linux man page
source: "https://linux.die.net/man/3/qresizeevent"
---

# qresizeevent(3) - Linux man page

## Name

QResizeEvent - Event parameters for resize events

## Synopsis

#include <qevent.h>

Inherits QEvent.

**Public Members**

**QResizeEvent** ( const QSize & size, const QSize & oldSize )
**const QSize & size** () const
**const QSize & oldSize** () const

## Description

The QResizeEvent class contains event parameters for resize events.

Resize events are sent to widgets that have been resized.

The event handler QWidget::resizeEvent() receives resize events.

See also QWidget::size, QWidget::geometry, and Event Classes.

## Member Function Documentation

## QResizeEvent::QResizeEvent ( const QSize & size, const QSize & oldSize )

Constructs a resize event with the new and old widget sizes, *size* and *oldSize* respectively.

## const QSize & QResizeEvent::oldSize () const

Returns the old size of the widget.

## const QSize & QResizeEvent::size () const

Returns the new size of the widget, which is the same as QWidget::size().

Examples:

## See Also

**[http://doc.trolltech.com/qresizeevent.html](http://doc.trolltech.com/qresizeevent.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qresizeevent.3qt) and the Qt version (3.3.8).