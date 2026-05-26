---
title: "qdomnodelist(3): QDomNode objects - Linux man page"
source: "https://linux.die.net/man/3/qdomnodelist"
---

# qdomnodelist(3) - Linux man page

## Name

QDomNodeList - List of QDomNode objects

## Synopsis

All the functions in this class are reentrant when Qt is built with thread support.</p>

#include <qdom.h>

**Public Members**

**QDomNodeList** ()
**QDomNodeList** ( const QDomNodeList & n )
**QDomNodeList & operator=** ( const QDomNodeList & n )
**bool operator==** ( const QDomNodeList & n ) const
**bool operator!=** ( const QDomNodeList & n ) const
**virtual ~QDomNodeList** ()
**virtual QDomNode item** ( int index ) const
**virtual uint length** () const
**uint count** () const

## Description

The QDomNodeList class is a list of QDomNode objects.

Lists can be obtained by QDomDocument::elementsByTagName() and QDomNode::childNodes(). The Document Object Model (DOM) requires these lists to be "live": whenever you change the underlying document, the contents of the list will get updated.

You can get a particular node from the list with item(). The number of items in the list is returned by count() (and by length()).

For further information about the Document Object Model see [http://www.w3.org/TR/REC-DOM-Level-1/](http://www.w3.org/TR/REC-DOM-Level-1/) and [http://www.w3.org/TR/DOM-Level-2-Core/](http://www.w3.org/TR/DOM-Level-2-Core/). For a more general introduction of the DOM implementation see the QDomDocument documentation.

See also QDomNode::childNodes(), QDomDocument::elementsByTagName(), and XML.

## Member Function Documentation

## QDomNodeList::QDomNodeList ()

Creates an empty node list.

## QDomNodeList::QDomNodeList ( const QDomNodeList & n )

Constructs a copy of *n* .

## QDomNodeList::~QDomNodeList () [virtual]

Destroys the object and frees its resources.

## uint QDomNodeList::count () const

Returns the number of nodes in the list.

This function is the same as length().

## QDomNode QDomNodeList::item ( int index ) const [virtual]

Returns the node at position *index* .

If *index* is negative or if *index* >= length() then a null node is returned (i.e. a node for which QDomNode::isNull() returns TRUE).

See also count().

## uint QDomNodeList::length () const [virtual]

Returns the number of nodes in the list.

This function is the same as count().

## bool QDomNodeList::operator!= ( const QDomNodeList & n ) const

Returns TRUE the node list *n* and this node list are not equal; otherwise returns FALSE.

## QDomNodeList & QDomNodeList::operator= ( const QDomNodeList & n )

Assigns *n* to this node list.

## bool QDomNodeList::operator== ( const QDomNodeList & n ) const

Returns TRUE if the node list *n* and this node list are equal; otherwise returns FALSE.

## See Also

**[http://doc.trolltech.com/qdomnodelist.html](http://doc.trolltech.com/qdomnodelist.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qdomnodelist.3qt) and the Qt version (3.3.8).