---
title: qstrilist(3) - Linux man page
source: "https://linux.die.net/man/3/qstrilist"
---

# qstrilist(3) - Linux man page

## Name

QStrIList - Doubly-linked list of char* with case-insensitive comparison

## Synopsis

#include <qstrlist.h>

Inherits QStrList.

**Public Members**

**QStrIList** ( bool deepCopies = TRUE )
**~QStrIList** ()

## Description

The QStrIList class provides a doubly-linked list of char* with case-insensitive comparison.

This class is a QPtrList<char> instance (a list of char*).

QStrIList is identical to QStrList except that the virtual compareItems() function is reimplemented to compare strings case-insensitively. The inSort() function inserts strings in a sorted order. In general it is fastest to insert the strings as they come and sort() at the end; inSort() is useful when you just have to add a few extra strings to an already sorted list.

The QStrListIterator class works for QStrIList.

See also QStringList, Collection Classes, and Non-GUI Classes.

## Member Function Documentation

## QStrIList::QStrIList ( bool deepCopies = TRUE )

Constructs a list of strings. Will make deep copies of all inserted strings if *deepCopies* is TRUE, or use shallow copies if *deepCopies* is FALSE.

## QStrIList::~QStrIList ()

Destroys the list. All strings are removed.

## See Also

**[http://doc.trolltech.com/qstrilist.html](http://doc.trolltech.com/qstrilist.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qstrilist.3qt) and the Qt version (3.3.8).