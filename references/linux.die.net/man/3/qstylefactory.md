---
title: "qstylefactory(3): Creates QStyle objects - Linux man page"
source: "https://linux.die.net/man/3/qstylefactory"
---

# qstylefactory(3) - Linux man page

## Name

QStyleFactory - Creates QStyle objects

## Synopsis

#include <qstylefactory.h>

**Static Public Members**

<li class=fn>QStringList **keys** () <li class=fn>QStyle * **create** ( const QString & key )

## Description

The QStyleFactory class creates QStyle objects.

The style factory creates a QStyle object for a given key with QStyleFactory::create(key).

The styles are either built-in or dynamically loaded from a style plugin (see QStylePlugin).

QStyleFactory::keys() returns a list of valid keys, typically including "Windows", "Motif", "CDE", "MotifPlus", "Platinum"," SGI" and "Compact". Depending on the platform, "WindowsXP"," Aqua" or "Macintosh" may be available.

## Member Function Documentation

## QStyle * QStyleFactory::create ( const QString & key ) [static]

Creates a QStyle object that matches *key* case-insensitively. This is either a built-in style, or a style from a style plugin.

See also keys().

Example: themes/wood.cpp.

## QStringList QStyleFactory::keys () [static]

Returns the list of keys this factory can create styles for.

See also create().

Example: themes/themes.cpp.

## See Also

**[http://doc.trolltech.com/qstylefactory.html](http://doc.trolltech.com/qstylefactory.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qstylefactory.3qt) and the Qt version (3.3.8).