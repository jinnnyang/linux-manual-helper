---
title: "qbitval(3): Internal class, used with QBitArray - Linux man page"
source: "https://linux.die.net/man/3/qbitval"
---

# qbitval(3) - Linux man page

## Name

QBitVal - Internal class, used with QBitArray

## Synopsis

All the functions in this class are reentrant when Qt is built with thread support.</p>

#include <qbitarray.h>

**Public Members**

**QBitVal** ( QBitArray * a, uint i )
**operator int** ()
**QBitVal & operator=** ( const QBitVal & v )
**QBitVal & operator=** ( bool v )

## Description

The QBitVal class is an internal class, used with QBitArray.

The QBitVal is required by the indexing [] operator on bit arrays. It is not for use in any other context.

See also Collection Classes.

## Member Function Documentation

## QBitVal::QBitVal ( QBitArray * a, uint i )

Constructs a reference to element *i* in the QBitArray *a* . This is what QBitArray::operator[] constructs its return value with.

## QBitVal::operator int ()

Returns the value referenced by the QBitVal.

## QBitVal & QBitVal::operator= ( const QBitVal & v )

Sets the value referenced by the QBitVal to that referenced by QBitVal *v* .

## QBitVal & QBitVal::operator= ( bool v )

This is an overloaded member function, provided for convenience. It behaves essentially like the above function.

Sets the value referenced by the QBitVal to *v* .

## See Also

**[http://doc.trolltech.com/qbitval.html](http://doc.trolltech.com/qbitval.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qbitval.3qt) and the Qt version (3.3.8).