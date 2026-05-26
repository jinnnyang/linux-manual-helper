---
title: qxmlentityresolver(3) - Linux man page
source: "https://linux.die.net/man/3/qxmlentityresolver"
---

# qxmlentityresolver(3) - Linux man page

## Name

QXmlEntityResolver - Interface to resolve external entities contained in XML data

## Synopsis

All the functions in this class are reentrant when Qt is built with thread support.</p>

#include <qxml.h>

Inherited by QXmlDefaultHandler.

**Public Members**

**virtual bool resolveEntity** ( const QString & publicId, const QString & systemId, QXmlInputSource *& ret ) = 0
**virtual QString errorString** () = 0

## Description

The QXmlEntityResolver class provides an interface to resolve external entities contained in XML data.

If an application needs to implement customized handling for external entities, it must implement this interface, i.e. resolveEntity(), and register it with QXmlReader::setEntityResolver().

See also the Introduction to SAX2.

See also QXmlDTDHandler, QXmlDeclHandler, QXmlContentHandler, QXmlErrorHandler, QXmlLexicalHandler, and XML.

## Member Function Documentation

## QString QXmlEntityResolver::errorString () [pure virtual]

The reader calls this function to get an error string if any of the handler functions returns FALSE.

## bool QXmlEntityResolver::resolveEntity ( const QString & publicId, const QString & systemId, QXmlInputSource *& ret ) [pure virtual]

The reader calls this function before it opens any external entity, except the top-level document entity. The application may request the reader to resolve the entity itself ( *ret* is 0) or to use an entirely different input source ( *ret* points to the input source).

The reader deletes the input source *ret* when it no longer needs it, so you should allocate it on the heap with new.

The argument *publicId* is the public identifier of the external entity, *systemId* is the system identifier of the external entity and *ret* is the return value of this function. If *ret* is 0 the reader should resolve the entity itself, if it is non-zero it must point to an input source which the reader uses instead.

If this function returns FALSE the reader stops parsing and reports an error. The reader uses the function errorString() to get the error message.

## See Also

**[http://doc.trolltech.com/qxmlentityresolver.html](http://doc.trolltech.com/qxmlentityresolver.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qxmlentityresolver.3qt) and the Qt version (3.3.8).