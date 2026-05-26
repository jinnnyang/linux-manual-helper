---
title: qxmldefaulthandler(3) - Linux man page
source: "https://linux.die.net/man/3/qxmldefaulthandler"
---

# qxmldefaulthandler(3) - Linux man page

## Name

QXmlDefaultHandler - Default implementation of all the XML handler classes

## Synopsis

All the functions in this class are reentrant when Qt is built with thread support.</p>

#include <qxml.h>

Inherits QXmlContentHandler, QXmlErrorHandler, QXmlDTDHandler, QXmlEntityResolver, QXmlLexicalHandler, and QXmlDeclHandler.

**Public Members**

**QXmlDefaultHandler** ()
**virtual ~QXmlDefaultHandler** ()

## Description

The QXmlDefaultHandler class provides a default implementation of all the XML handler classes.

Very often we are only interested in parts of the things that the reader reports. This class implements a default behaviour for the handler classes (i.e. most of the time do nothing). Usually this is the class you subclass for implementing your own customized handler.

See also the Introduction to SAX2.

See also QXmlDTDHandler, QXmlDeclHandler, QXmlContentHandler, QXmlEntityResolver, QXmlErrorHandler, QXmlLexicalHandler, and XML.

## Member Function Documentation

## QXmlDefaultHandler::QXmlDefaultHandler ()

Constructor.

## QXmlDefaultHandler::~QXmlDefaultHandler () [virtual]

Destructor.

## See Also

**[http://doc.trolltech.com/qxmldefaulthandler.html](http://doc.trolltech.com/qxmldefaulthandler.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qxmldefaulthandler.3qt) and the Qt version (3.3.8).