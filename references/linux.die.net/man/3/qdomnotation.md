---
title: "qdomnotation(3): Represents XML notation - Linux man page"
source: "https://linux.die.net/man/3/qdomnotation"
---

# qdomnotation(3) - Linux man page

## Name

QDomNotation - Represents an XML notation

## Synopsis

All the functions in this class are reentrant when Qt is built with thread support.</p>

#include <qdom.h>

Inherits QDomNode.

**Public Members**

**QDomNotation** ()
**QDomNotation** ( const QDomNotation & x )
**QDomNotation & operator=** ( const QDomNotation & x )
**~QDomNotation** ()
**QString publicId** () const
**QString systemId** () const
**virtual QDomNode::NodeType nodeType** () const
**virtual bool isNotation** () const

## Description

The QDomNotation class represents an XML notation.

A notation either declares, by name, the format of an unparsed entity (see section 4.7 of the XML 1.0 specification), or is used for formal declaration of processing instruction targets (see section 2.6 of the XML 1.0 specification).

DOM does not support editing notation nodes; they are therefore read-only.

A notation node does not have any parent.

You can retrieve the publicId() and systemId() from a notation node.

For further information about the Document Object Model see [http://www.w3.org/TR/REC-DOM-Level-1/](http://www.w3.org/TR/REC-DOM-Level-1/) and [http://www.w3.org/TR/DOM-Level-2-Core/](http://www.w3.org/TR/DOM-Level-2-Core/). For a more general introduction of the DOM implementation see the QDomDocument documentation.

See also XML.

## Member Function Documentation

## QDomNotation::QDomNotation ()

Constructor.

## QDomNotation::QDomNotation ( const QDomNotation & x )

Constructs a copy of *x* .

The data of the copy is shared (shallow copy): modifying one node will also change the other. If you want to make a deep copy, use cloneNode().

## QDomNotation::~QDomNotation ()

Destroys the object and frees its resources.

## bool QDomNotation::isNotation () const [virtual]

Returns TRUE.

Reimplemented from QDomNode.

## QDomNode::NodeType QDomNotation::nodeType () const [virtual]

Returns NotationNode.

Reimplemented from QDomNode.

## QDomNotation & QDomNotation::operator= ( const QDomNotation & x )

Assigns *x* to this DOM notation.

The data of the copy is shared (shallow copy): modifying one node will also change the other. If you want to make a deep copy, use cloneNode().

## QString QDomNotation::publicId () const

Returns the public identifier of this notation.

## QString QDomNotation::systemId () const

Returns the system identifier of this notation.

## See Also

**[http://doc.trolltech.com/qdomnotation.html](http://doc.trolltech.com/qdomnotation.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qdomnotation.3qt) and the Qt version (3.3.8).