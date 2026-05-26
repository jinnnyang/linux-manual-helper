---
title: "qtextencoder(3): State-based encoder - Linux man page"
source: "https://linux.die.net/man/3/qtextencoder"
---

# qtextencoder(3) - Linux man page

## Name

QTextEncoder - State-based encoder

## Synopsis

All the functions in this class are reentrant when Qt is built with thread support.</p>

#include <qtextcodec.h>

**Public Members**

**virtual ~QTextEncoder** ()
**virtual QCString fromUnicode** ( const QString & uc, int & lenInOut ) = 0

## Description

The QTextEncoder class provides a state-based encoder.

The encoder converts Unicode into another format, remembering any state that is required between calls.

See also QTextCodec::makeEncoder() and Internationalization with Qt.

## Member Function Documentation

## QTextEncoder::~QTextEncoder () [virtual]

Destroys the encoder.

## QCString QTextEncoder::fromUnicode ( const QString & uc, int & lenInOut ) [pure virtual]

Converts *lenInOut* characters (not bytes) from *uc* , producing a QCString. *lenInOut* will be set to the length of the result (in bytes).

The encoder is free to record state to use when subsequent calls are made to this function (for example, it might change modes with escape sequences if needed during the encoding of one string, then assume that mode applies when a subsequent call begins).

## See Also

**[http://doc.trolltech.com/qtextencoder.html](http://doc.trolltech.com/qtextencoder.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qtextencoder.3qt) and the Qt version (3.3.8).