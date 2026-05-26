---
title: "qcdestyle(3): CDE look/feel - Linux man page"
source: "https://linux.die.net/man/3/qcdestyle"
---

# qcdestyle(3) - Linux man page

## Name

QCDEStyle - CDE look and feel

## Synopsis

#include <qcdestyle.h>

Inherits QMotifStyle.

**Public Members**

**QCDEStyle** ( bool useHighlightCols = FALSE )
**virtual ~QCDEStyle** ()

## Description

The QCDEStyle class provides a CDE look and feel.

This style provides a slightly improved Motif look similar to some versions of the Common Desktop Environment (CDE). The main differences are thinner frames and more modern radio buttons and checkboxes. Together with a dark background and a bright text/foreground color, the style looks quite attractive (at least for Motif fans).

Note that the functions provided by QCDEStyle are reimplementations of QStyle functions; see QStyle for their documentation.

See also Widget Appearance and Style.

## Member Function Documentation

## QCDEStyle::QCDEStyle ( bool useHighlightCols = FALSE )

Constructs a QCDEStyle.

If *useHighlightCols* is FALSE (the default), then the style will polish the application's color palette to emulate the Motif way of highlighting, which is a simple inversion between the base and the text color.

## QCDEStyle::~QCDEStyle () [virtual]

Destroys the style.

## See Also

**[http://doc.trolltech.com/qcdestyle.html](http://doc.trolltech.com/qcdestyle.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qcdestyle.3qt) and the Qt version (3.3.8).