---
title: quridrag(3) - Linux man page
source: "https://linux.die.net/man/3/quridrag"
---

# quridrag(3) - Linux man page

## Name

QUriDrag - Drag object for a list of URI references

## Synopsis

#include <qdragobject.h>

Inherits QStoredDrag.

**Public Members**

**QUriDrag** ( QStrList uris, QWidget * dragSource = 0, const char * name = 0 )
**QUriDrag** ( QWidget * dragSource = 0, const char * name = 0 )
**~QUriDrag** ()
**void setFilenames ( const QStringList & fnames )** *(obsolete)*
**void setFileNames** ( const QStringList & fnames )
**void setUnicodeUris** ( const QStringList & uuris )
**virtual void setUris** ( QStrList uris )

**Static Public Members**

**QString uriToLocalFile** ( const char * uri )
**QCString localFileToUri** ( const QString & filename )
**QString uriToUnicodeUri** ( const char * uri )
**QCString unicodeUriToUri** ( const QString & uuri )
**bool canDecode** ( const QMimeSource * e )
**bool decode** ( const QMimeSource * e, QStrList & l )
**bool decodeToUnicodeUris** ( const QMimeSource * e, QStringList & l )
**bool decodeLocalFiles** ( const QMimeSource * e, QStringList & l )

## Description

The QUriDrag class provides a drag object for a list of URI references.

URIs are a useful way to refer to files that may be distributed across multiple machines. A URI will often refer to a file on a machine local to both the drag source and the drop target, so the URI can be equivalent to passing a file name but is more extensible.

Use URIs in Unicode form so that the user can comfortably edit and view them. For use in HTTP or other protocols, use the correctly escaped ASCII form.

You can convert a list of file names to file URIs using setFileNames(), or into human-readble form with setUnicodeUris().

Static functions are provided to convert between filenames and URIs, e.g. uriToLocalFile() and localFileToUri(), and to and from human-readable form, e.g. uriToUnicodeUri(), unicodeUriToUri(). You can also decode URIs from a mimesource into a list with decodeLocalFiles() and decodeToUnicodeUris().

See also Drag And Drop Classes.

## Member Function Documentation

## QUriDrag::QUriDrag ( QStrList uris, QWidget * dragSource = 0, const char * name = 0 )

Constructs an object to drag the list of URIs in *uris* . The *dragSource* and *name* arguments are passed on to QStoredDrag. Note that URIs are always in escaped UTF8 encoding.

## QUriDrag::QUriDrag ( QWidget * dragSource = 0, const char * name = 0 )

Constructs an object to drag. You must call setUris() before you start the drag(). Passes *dragSource* and *name* to the QStoredDrag constructor.

## QUriDrag::~QUriDrag ()

Destroys the object.

## bool QUriDrag::canDecode ( const QMimeSource * e ) [static]

Returns TRUE if decode() would be able to decode *e* ; otherwise returns FALSE.

## bool QUriDrag::decode ( const QMimeSource * e, QStrList & l ) [static]

Decodes URIs from *e* , placing the result in *l* (which is first cleared).

Returns TRUE if *e* contained a valid list of URIs; otherwise returns FALSE.

Example: dirview/dirview.cpp.

## bool QUriDrag::decodeLocalFiles ( const QMimeSource * e, QStringList & l ) [static]

Decodes URIs from the mime source event *e* , converts them to local files if they refer to local files, and places them in *l* (which is first cleared).

Returns TRUE if *contained* a valid list of URIs; otherwise returns FALSE. The list will be empty if no URIs were local files.

Example: fileiconview/qfileiconview.cpp.

## bool QUriDrag::decodeToUnicodeUris ( const QMimeSource * e, QStringList & l ) [static]

Decodes URIs from the mime source event *e* , converts them to Unicode URIs (only useful for displaying to humans), placing them in *l* (which is first cleared).

Returns TRUE if *contained* a valid list of URIs; otherwise returns FALSE.

## QCString QUriDrag::localFileToUri ( const QString & filename ) [static]

Returns the URI equivalent to the absolute local file *filename* .

See also uriToLocalFile().

## void QUriDrag::setFileNames ( const QStringList & fnames )

Sets the URIs to be the local-file URIs equivalent to *fnames* .

See also localFileToUri() and setUris().

Example: dirview/dirview.cpp.

## void QUriDrag::setFilenames ( const QStringList & fnames )

**This function is obsolete.** It is provided to keep old source working. We strongly advise against using it in new code.

Use setFileNames() instead (notice the N).

## void QUriDrag::setUnicodeUris ( const QStringList & uuris )

Sets the URIs in *uuris* to be the Unicode URIs (only useful for displaying to humans).

See also localFileToUri() and setUris().

## void QUriDrag::setUris ( QStrList uris ) [virtual]

Changes the list of *uris* to be dragged.

Note that URIs are always in escaped UTF8 encoding.

## QCString QUriDrag::unicodeUriToUri ( const QString & uuri ) [static]

Returns the URI equivalent of the Unicode URI given in *uuri* (only useful for displaying to humans).

See also uriToLocalFile().

## QString QUriDrag::uriToLocalFile ( const char * uri ) [static]

Returns the name of a local file equivalent to *uri* or a null string if *uri* is not a local file.

Note that URIs are always in escaped UTF8 encoding.

See also localFileToUri().

Example: dirview/dirview.cpp.

## QString QUriDrag::uriToUnicodeUri ( const char * uri ) [static]

Returns the Unicode URI (only useful for displaying to humans) equivalent of *uri* .

Note that URIs are always in escaped UTF8 encoding.

See also localFileToUri().

## See Also

**[http://doc.trolltech.com/quridrag.html](http://doc.trolltech.com/quridrag.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (quridrag.3qt) and the Qt version (3.3.8).