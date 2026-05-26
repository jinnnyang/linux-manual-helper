---
title: qdomcdatasection(3) - Linux man page
source: "https://linux.die.net/man/3/qdomcdatasection"
---

# qdomcdatasection(3) - Linux man page

## Name

QDomCDATASection - Represents an XML CDATA section

## Synopsis

All the functions in this class are reentrant when Qt is built with thread support.</p>

#include <qdom.h>

Inherits QDomText.

**Public Members**

**QDomCDATASection** ()
**QDomCDATASection** ( const QDomCDATASection & x )
**QDomCDATASection & operator=** ( const QDomCDATASection & x )
**~QDomCDATASection** ()
**virtual QDomNode::NodeType nodeType** () const
**virtual bool isCDATASection** () const

## Description

The QDomCDATASection class represents an XML CDATA section.

CDATA sections are used to escape blocks of text containing characters that would otherwise be regarded as markup. The only delimiter that is recognized in a CDATA section is the "]]>" string that terminates the CDATA section. CDATA sections cannot be nested. Their primary purpose is for including material such as XML fragments, without needing to escape all the delimiters.

Adjacent QDomCDATASection nodes are not merged by the QDomNode::normalize() function.

For further information about the Document Object Model see [http://www.w3.org/TR/REC-DOM-Level-1/](http://www.w3.org/TR/REC-DOM-Level-1/) and [http://www.w3.org/TR/DOM-Level-2-Core/](http://www.w3.org/TR/DOM-Level-2-Core/). For a more general introduction of the DOM implementation see the QDomDocument documentation.

See also XML.

## Member Function Documentation

## QDomCDATASection::QDomCDATASection ()

Constructs an empty CDATA section. To create a CDATA section with content, use the QDomDocument::createCDATASection() function.

## QDomCDATASection::QDomCDATASection ( const QDomCDATASection & x )

Constructs a copy of *x* .

The data of the copy is shared (shallow copy): modifying one node will also change the other. If you want to make a deep copy, use cloneNode().

## QDomCDATASection::~QDomCDATASection ()

Destroys the object and frees its resources.

## bool QDomCDATASection::isCDATASection () const [virtual]

Returns TRUE.

Reimplemented from QDomNode.

## QDomNode::NodeType QDomCDATASection::nodeType () const [virtual]

Returns CDATASection.

Reimplemented from QDomText.

## QDomCDATASection & QDomCDATASection::operator= ( const QDomCDATASection & x )

Assigns *x* to this CDATA section.

The data of the copy is shared (shallow copy): modifying one node will also change the other. If you want to make a deep copy, use cloneNode().

## See Also

**[http://doc.trolltech.com/qdomcdatasection.html](http://doc.trolltech.com/qdomcdatasection.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qdomcdatasection.3qt) and the Qt version (3.3.8).