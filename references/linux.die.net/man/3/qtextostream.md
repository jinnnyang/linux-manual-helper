---
title: qtextostream(3) - Linux man page
source: "https://linux.die.net/man/3/qtextostream"
---

# qtextostream(3) - Linux man page

## Name

QTextOStream - Convenience class for output streams

## Synopsis

All the functions in this class are reentrant when Qt is built with thread support.</p>

#include <qtextstream.h>

Inherits QTextStream.

**Public Members**

**QTextOStream** ( QString * s )
**QTextOStream** ( QByteArray ba )
**QTextOStream** ( FILE * f )

## Description

The QTextOStream class is a convenience class for output streams.

This class provides a shorthand for creating simple output QTextStreams without having to pass a *mode* argument to the constructor.

This makes it easy for example, to write things like this:

```
QString result;
QTextOStream(&result) << "pi = " << 3.14;
```

See also Input/Output and Networking and Text Related Classes.

## Member Function Documentation

## QTextOStream::QTextOStream ( QString * s )

Constructs a stream to write to string *s* .

## QTextOStream::QTextOStream ( QByteArray ba )

Constructs a stream to write to the array *ba* .

## QTextOStream::QTextOStream ( FILE * f )

Constructs a stream to write to the file *f* .

## See Also

**[http://doc.trolltech.com/qtextostream.html](http://doc.trolltech.com/qtextostream.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qtextostream.3qt) and the Qt version (3.3.8).