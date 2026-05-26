---
title: qkbddriverfactory(3) - Linux man page
source: "https://linux.die.net/man/3/qkbddriverfactory"
---

# qkbddriverfactory(3) - Linux man page

## Name

QKbdDriverFactory - Creates QWSKeyboardHandler objects for Qt/Embedded

## Synopsis

#include <qkbddriverfactory_qws.h>

**Static Public Members**

<li class=fn>QStringList **keys** () <li class=fn>QWSKeyboardHandler * **create** ( const QString & key, const QString & device )

## Description

The QKbdDriverFactory class creates QWSKeyboardHandler objects for Qt/Embedded.

The graphics driver factory creates a QWSKeyboardHandler object for a given key with QKbdDriverFactory::create(key).

The drivers are either built-in or dynamically loaded from a driver plugin (see QKbdDriverPlugin).

This class is only available in Qt/Embedded.

QKbdDriverFactory::keys() returns a list of valid keys.

## Member Function Documentation

## QWSKeyboardHandler * QKbdDriverFactory::create ( const QString & key, const QString & device ) [static]

Creates a QWSKeyboardHandler object that matches *key* for device *device* . This is either a built-in driver, or a driver from a driver plugin.

See also keys().

## QStringList QKbdDriverFactory::keys () [static]

Returns the list of keys this factory can create drivers for.

See also create().

## See Also

**[http://doc.trolltech.com/qkbddriverfactory.html](http://doc.trolltech.com/qkbddriverfactory.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qkbddriverfactory.3qt) and the Qt version (3.3.8).