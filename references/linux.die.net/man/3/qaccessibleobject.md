---
title: qaccessibleobject(3) - Linux man page
source: "https://linux.die.net/man/3/qaccessibleobject"
---

# qaccessibleobject(3) - Linux man page

## Name

QAccessibleObject - Implements parts of the QAccessibleInterface for QObjects

## Synopsis

#include <qaccessible.h>

Inherits QObject and QAccessibleInterface.

**Public Members**

**QAccessibleObject** ( QObject * object )
**virtual ~QAccessibleObject** ()

**Protected Members**

**QObject * object** () const

## Description

The QAccessibleObject class implements parts of the QAccessibleInterface for QObjects.

This class is mainly provided for convenience. All subclasses of the QAccessibleInterface should use this class as the base class.

See also Miscellaneous Classes.

## Member Function Documentation

## QAccessibleObject::QAccessibleObject ( QObject * object )

Creates a QAccessibleObject for *object* .

## QAccessibleObject::~QAccessibleObject () [virtual]

Destroys the QAccessibleObject.

This only happens when a call to release() decrements the internal reference counter to zero.

## QObject * QAccessibleObject::object () const [protected]

Returns the QObject for which this QAccessibleInterface implementation provides information. Use isValid() to make sure the object pointer is safe to use.

## See Also

**[http://doc.trolltech.com/qaccessibleobject.html](http://doc.trolltech.com/qaccessibleobject.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qaccessibleobject.3qt) and the Qt version (3.3.8).