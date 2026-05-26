---
title: "qxmlattributes(3): XML attribs - Linux man page"
source: "https://linux.die.net/man/3/qxmlattributes"
---

# qxmlattributes(3) - Linux man page

## Name

QXmlAttributes - XML attributes

## Synopsis

All the functions in this class are reentrant when Qt is built with thread support.</p>

#include <qxml.h>

**Public Members**

**QXmlAttributes** ()
**virtual ~QXmlAttributes** ()
**int index** ( const QString & qName ) const
**int index** ( const QString & uri, const QString & localPart ) const
**int length** () const
**int count** () const
**QString localName** ( int index ) const
**QString qName** ( int index ) const
**QString uri** ( int index ) const
**QString type** ( int index ) const
**QString type** ( const QString & qName ) const
**QString type** ( const QString & uri, const QString & localName ) const
**QString value** ( int index ) const
**QString value** ( const QString & qName ) const
**QString value** ( const QString & uri, const QString & localName ) const
**void clear** ()
**void append** ( const QString & qName, const QString & uri, const QString & localPart, const QString & value )

## Description

The QXmlAttributes class provides XML attributes.

If attributes are reported by QXmlContentHandler::startElement() this class is used to pass the attribute values.

Use index() to locate the position of an attribute in the list, count() to retrieve the number of attributes, and clear() to remove the attributes. New attributes can be added with append(). Use type() to get an attribute's type and value() to get its value. The attribute's name is available from localName() or qName(), and its namespace URI from uri().

See also XML.

## Member Function Documentation

## QXmlAttributes::QXmlAttributes ()

Constructs an empty attribute list.

## QXmlAttributes::~QXmlAttributes () [virtual]

Destroys the attributes object.

## void QXmlAttributes::append ( const QString & qName, const QString & uri, const QString & localPart, const QString & value )

Appends a new attribute entry to the list of attributes. The qualified name of the attribute is *qName* , the namespace URI is *uri* and the local name is *localPart* . The value of the attribute is *value* .

See also qName(), uri(), localName(), and value().

## void QXmlAttributes::clear ()

Clears the list of attributes.

See also append().

## int QXmlAttributes::count () const

Returns the number of attributes in the list. This function is equivalent to length().

## int QXmlAttributes::index ( const QString & qName ) const

Looks up the index of an attribute by the qualified name *qName* .

Returns the index of the attribute or -1 if it wasn't found.

See also the namespace description.

## int QXmlAttributes::index ( const QString & uri, const QString & localPart ) const

This is an overloaded member function, provided for convenience. It behaves essentially like the above function.

Looks up the index of an attribute by a namespace name.

*uri* specifies the namespace URI, or an empty string if the name has no namespace URI. *localPart* specifies the attribute's local name.

Returns the index of the attribute, or -1 if it wasn't found.

See also the namespace description.

## int QXmlAttributes::length () const

Returns the number of attributes in the list.

See also count().

Example: xml/tagreader-with-features/structureparser.cpp.

## QString QXmlAttributes::localName ( int index ) const

Looks up an attribute's local name for the attribute at position *index* . If no namespace processing is done, the local name is QString::null.

See also the namespace description.

## QString QXmlAttributes::qName ( int index ) const

Looks up an attribute's XML 1.0 qualified name for the attribute at position *index* .

See also the namespace description.

Example: xml/tagreader-with-features/structureparser.cpp.

## QString QXmlAttributes::type ( int index ) const

Looks up an attribute's type for the attribute at position *index* .

Currently only "CDATA" is returned.

## QString QXmlAttributes::type ( const QString & qName ) const

This is an overloaded member function, provided for convenience. It behaves essentially like the above function.

Looks up an attribute's type for the qualified name *qName* .

Currently only "CDATA" is returned.

## QString QXmlAttributes::type ( const QString & uri, const QString & localName ) const

This is an overloaded member function, provided for convenience. It behaves essentially like the above function.

Looks up an attribute's type by namespace name.

*uri* specifies the namespace URI and *localName* specifies the local name. If the name has no namespace URI, use an empty string for *uri* .

Currently only "CDATA" is returned.

## QString QXmlAttributes::uri ( int index ) const

Looks up an attribute's namespace URI for the attribute at position *index* . If no namespace processing is done or if the attribute has no namespace, the namespace URI is QString::null.

See also the namespace description.

Example: xml/tagreader-with-features/structureparser.cpp.

## QString QXmlAttributes::value ( int index ) const

Looks up an attribute's value for the attribute at position *index* .

## QString QXmlAttributes::value ( const QString & qName ) const

This is an overloaded member function, provided for convenience. It behaves essentially like the above function.

Looks up an attribute's value for the qualified name *qName* .

See also the namespace description.

## QString QXmlAttributes::value ( const QString & uri, const QString & localName ) const

This is an overloaded member function, provided for convenience. It behaves essentially like the above function.

Looks up an attribute's value by namespace name.

*uri* specifies the namespace URI, or an empty string if the name has no namespace URI. *localName* specifies the attribute's local name.

See also the namespace description.

## See Also

**[http://doc.trolltech.com/qxmlattributes.html](http://doc.trolltech.com/qxmlattributes.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qxmlattributes.3qt) and the Qt version (3.3.8).