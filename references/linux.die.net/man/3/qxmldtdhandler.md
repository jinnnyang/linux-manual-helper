---
title: qxmldtdhandler(3) - Linux man page
source: "https://linux.die.net/man/3/qxmldtdhandler"
---

# qxmldtdhandler(3) - Linux man page

## Name

QXmlDTDHandler - Interface to report DTD content of XML data

## Synopsis

All the functions in this class are reentrant when Qt is built with thread support.</p>

#include <qxml.h>

Inherited by QXmlDefaultHandler.

**Public Members**

**virtual bool notationDecl** ( const QString & name, const QString & publicId, const QString & systemId ) = 0
**virtual bool unparsedEntityDecl** ( const QString & name, const QString & publicId, const QString & systemId, const QString & notationName ) = 0
**virtual QString errorString** () = 0

## Description

The QXmlDTDHandler class provides an interface to report DTD content of XML data.

If an application needs information about notations and unparsed entities, it can implement this interface and register an instance with QXmlReader::setDTDHandler().

Note that this interface includes only those DTD events that the XML recommendation requires processors to report, i.e. notation and unparsed entity declarations using notationDecl() and unparsedEntityDecl() respectively.

See also the Introduction to SAX2.

See also QXmlDeclHandler, QXmlContentHandler, QXmlEntityResolver, QXmlErrorHandler, QXmlLexicalHandler, and XML.

## Member Function Documentation

## QString QXmlDTDHandler::errorString () [pure virtual]

The reader calls this function to get an error string if any of the handler functions returns FALSE.

## bool QXmlDTDHandler::notationDecl ( const QString & name, const QString & publicId, const QString & systemId ) [pure virtual]

The reader calls this function when it has parsed a notation declaration.

The argument *name* is the notation name, *publicId* is the notation's public identifier and *systemId* is the notation's system identifier.

If this function returns FALSE the reader stops parsing and reports an error. The reader uses the function errorString() to get the error message.

## bool QXmlDTDHandler::unparsedEntityDecl ( const QString & name, const QString & publicId, const QString & systemId, const QString & notationName ) [pure virtual]

The reader calls this function when it finds an unparsed entity declaration.

The argument *name* is the unparsed entity's name, *publicId* is the entity's public identifier, *systemId* is the entity's system identifier and *notationName* is the name of the associated notation.

If this function returns FALSE the reader stops parsing and reports an error. The reader uses the function errorString() to get the error message.

## See Also

**[http://doc.trolltech.com/qxmldtdhandler.html](http://doc.trolltech.com/qxmldtdhandler.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qxmldtdhandler.3qt) and the Qt version (3.3.8).