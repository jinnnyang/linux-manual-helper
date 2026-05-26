---
title: qglayoutiterator(3) - Linux man page
source: "https://linux.die.net/man/3/qglayoutiterator"
---

# qglayoutiterator(3) - Linux man page

## Name

QGLayoutIterator - Abstract base class of internal layout iterators

## Synopsis

#include <qlayout.h>

**Public Members**

**virtual ~QGLayoutIterator** ()
**virtual QLayoutItem * next** () = 0
**virtual QLayoutItem * current** () = 0
**virtual QLayoutItem * takeCurrent** () = 0

## Description

The QGLayoutIterator class is an abstract base class of internal layout iterators.

(This class is *not* OpenGL related, it just happens to start with the letters QGL...)

Subclass this class to create a custom layout. The functions that must be implemented are next(), current(), and takeCurrent().

The QGLayoutIterator implements the functionality of QLayoutIterator. Each subclass of QLayout needs a QGLayoutIterator subclass.

See also Widget Appearance and Style and Layout Management.

## Member Function Documentation

## QGLayoutIterator::~QGLayoutIterator () [virtual]

Destroys the iterator

## QLayoutItem * QGLayoutIterator::current () [pure virtual]

Implemented in subclasses to return the current item, or 0 if there is no current item.

Examples:

## QLayoutItem * QGLayoutIterator::next () [pure virtual]

Implemented in subclasses to move the iterator to the next item and return that item, or 0 if there is no next item.

Examples:

## QLayoutItem * QGLayoutIterator::takeCurrent () [pure virtual]

Implemented in subclasses. The function must remove the current item from the layout without deleting it, move the iterator to the next item and return the removed item, or 0 if no item was removed.

Examples:

## See Also

**[http://doc.trolltech.com/qglayoutiterator.html](http://doc.trolltech.com/qglayoutiterator.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qglayoutiterator.3qt) and the Qt version (3.3.8).