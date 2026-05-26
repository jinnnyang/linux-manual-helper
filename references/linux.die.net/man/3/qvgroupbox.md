---
title: qvgroupbox(3) - Linux man page
source: "https://linux.die.net/man/3/qvgroupbox"
---

# qvgroupbox(3) - Linux man page

## Name

QVGroupBox - Organizes a group of widgets in a vertical column

## Synopsis

#include <qvgroupbox.h>

Inherits QGroupBox.

**Public Members**

**QVGroupBox** ( QWidget * parent = 0, const char * name = 0 )
**QVGroupBox** ( const QString & title, QWidget * parent = 0, const char * name = 0 )
**~QVGroupBox** ()

## Description

The QVGroupBox widget organizes a group of widgets in a vertical column.

QVGroupBox is a convenience class that offers a thin layer on top of QGroupBox. Think of it as a QVBox that offers a frame with a title.

<center>

**[Image Omitted]**

</center>

See also QHGroupBox, Widget Appearance and Style, Layout Management, and Organizers.

## Member Function Documentation

## QVGroupBox::QVGroupBox ( QWidget * parent = 0, const char * name = 0 )

Constructs a vertical group box with no title.

The *parent* and *name* arguments are passed on to the QWidget constructor.

## QVGroupBox::QVGroupBox ( const QString & title, QWidget * parent = 0, const char * name = 0 )

Constructs a vertical group box with the title *title* .

The *parent* and *name* arguments are passed on to the QWidget constructor.

## QVGroupBox::~QVGroupBox ()

Destroys the vertical group box, deleting its child widgets.

## See Also

**[http://doc.trolltech.com/qvgroupbox.html](http://doc.trolltech.com/qvgroupbox.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qvgroupbox.3qt) and the Qt version (3.3.8).