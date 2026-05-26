---
title: "qdomentity(3): Represents XML entity - Linux man page"
source: "https://linux.die.net/man/3/qdomentity"
---

# qdomentity(3) - Linux man page

## Name

QDomEntity - Represents an XML entity

## Synopsis

All the functions in this class are reentrant when Qt is built with thread support.</p>

#include <qdom.h>

Inherits QDomNode.

**Public Members**

**QDomEntity** ()
**QDomEntity** ( const QDomEntity & x )
**QDomEntity & operator=** ( const QDomEntity & x )
**~QDomEntity** ()
**virtual QString publicId** () const
**virtual QString systemId** () const
**virtual QString notationName** () const
**virtual QDomNode::NodeType nodeType** () const
**virtual bool isEntity** () const

## Description

The QDomEntity class represents an XML entity.

This class represents an entity in an XML document, either parsed or unparsed. Note that this models the entity itself not the entity declaration.

DOM does not support editing entity nodes; if a user wants to make changes to the contents of an entity, every related QDomEntityReference node must be replaced in the DOM tree by a clone of the entity's contents, and then the desired changes must be made to each of the clones instead. All the descendents of an entity node are read-only.

An entity node does not have any parent.

You can access the entity's publicId(), systemId() and notationName() when available.

For further information about the Document Object Model see [http://www.w3.org/TR/REC-DOM-Level-1/](http://www.w3.org/TR/REC-DOM-Level-1/) and [http://www.w3.org/TR/DOM-Level-2-Core/](http://www.w3.org/TR/DOM-Level-2-Core/). For a more general introduction of the DOM implementation see the QDomDocument documentation.

See also XML.

## Member Function Documentation

## QDomEntity::QDomEntity ()

Constructs an empty entity.

## QDomEntity::QDomEntity ( const QDomEntity & x )

Constructs a copy of *x* .

The data of the copy is shared (shallow copy): modifying one node will also change the other. If you want to make a deep copy, use cloneNode().

## QDomEntity::~QDomEntity ()

Destroys the object and frees its resources.

## bool QDomEntity::isEntity () const [virtual]

Returns TRUE.

Reimplemented from QDomNode.

## QDomNode::NodeType QDomEntity::nodeType () const [virtual]

Returns EntityNode.

Reimplemented from QDomNode.

## QString QDomEntity::notationName () const [virtual]

For unparsed entities this function returns the name of the notation for the entity. For parsed entities this function returns QString::null.

## QDomEntity & QDomEntity::operator= ( const QDomEntity & x )

Assigns *x* to this DOM entity.

The data of the copy is shared (shallow copy): modifying one node will also change the other. If you want to make a deep copy, use cloneNode().

## QString QDomEntity::publicId () const [virtual]

Returns the public identifier associated with this entity. If the public identifier was not specified QString::null is returned.

## QString QDomEntity::systemId () const [virtual]

Returns the system identifier associated with this entity. If the system identifier was not specified QString::null is returned.

## See Also

**[http://doc.trolltech.com/qdomentity.html](http://doc.trolltech.com/qdomentity.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qdomentity.3qt) and the Qt version (3.3.8).