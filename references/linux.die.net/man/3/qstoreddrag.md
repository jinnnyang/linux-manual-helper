---
title: qstoreddrag(3) - Linux man page
source: "https://linux.die.net/man/3/qstoreddrag"
---

# qstoreddrag(3) - Linux man page

## Name

QStoredDrag - Simple stored-value drag object for arbitrary MIME data

## Synopsis

#include <qdragobject.h>

Inherits QDragObject.

Inherited by QUriDrag and QColorDrag.

**Public Members**

**QStoredDrag** ( const char * mimeType, QWidget * dragSource = 0, const char * name = 0 )
**~QStoredDrag** ()
**virtual void setEncodedData** ( const QByteArray & encodedData )
**virtual QByteArray encodedData** ( const char * m ) const

## Description

The QStoredDrag class provides a simple stored-value drag object for arbitrary MIME data.

When a block of data has only one representation, you can use a QStoredDrag to hold it.

For more information about drag and drop, see the QDragObject class and the drag and drop documentation.

See also Drag And Drop Classes.

## Member Function Documentation

## QStoredDrag::QStoredDrag ( const char * mimeType, QWidget * dragSource = 0, const char * name = 0 )

Constructs a QStoredDrag. The *dragSource* and *name* are passed to the QDragObject constructor, and the format is set to *mimeType* .

The data will be unset. Use setEncodedData() to set it.

## QStoredDrag::~QStoredDrag ()

Destroys the drag object and frees up all allocated resources.

## QByteArray QStoredDrag::encodedData ( const char * m ) const [virtual]

Returns the stored data. *m* contains the data's format.

See also setEncodedData().

Reimplemented from QMimeSource.

## void QStoredDrag::setEncodedData ( const QByteArray & encodedData ) [virtual]

Sets the encoded data of this drag object to *encodedData* . The encoded data is what's delivered to the drop sites. It must be in a strictly defined and portable format.

The drag object can't be dropped (by the user) until this function has been called.

## See Also

**[http://doc.trolltech.com/qstoreddrag.html](http://doc.trolltech.com/qstoreddrag.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qstoreddrag.3qt) and the Qt version (3.3.8).