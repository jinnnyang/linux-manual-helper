---
title: "qhboxlayout(3): Lines up widgets horizontally - Linux man page"
source: "https://linux.die.net/man/3/qhboxlayout"
---

# qhboxlayout(3) - Linux man page

## Name

QHBoxLayout - Lines up widgets horizontally

## Synopsis

#include <qlayout.h>

Inherits QBoxLayout.

**Public Members**

**QHBoxLayout** ( QWidget * parent, int margin = 0, int spacing = -1, const char * name = 0 )
**QHBoxLayout** ( QLayout * parentLayout, int spacing = -1, const char * name = 0 )
**QHBoxLayout** ( int spacing = -1, const char * name = 0 )
**~QHBoxLayout** ()

## Description

The QHBoxLayout class lines up widgets horizontally.

This class is used to construct horizontal box layout objects. See QBoxLayout for more details.

The simplest use of the class is like this:

```
QBoxLayout * l = new QHBoxLayout( widget );
l->setAutoAdd( TRUE );
new QSomeWidget( widget );
new QSomeOtherWidget( widget );
new QAnotherWidget( widget );
```

or like this:

```
QBoxLayout * l = new QHBoxLayout( widget );
l->addWidget( existingChildOfWidget );
l->addWidget( anotherChildOfWidget );
```

<center>

**[Image Omitted]**

</center>

See also QVBoxLayout, QGridLayout, the Layout overview, Widget Appearance and Style, and Layout Management.

## Member Function Documentation

## QHBoxLayout::QHBoxLayout ( QWidget * parent, int margin = 0, int spacing = -1, const char * name = 0 )

Constructs a new top-level horizontal box called *name* , with parent *parent* .

The *margin* is the number of pixels between the edge of the widget and its managed children. The *spacing* is the default number of pixels between neighboring children. If *spacing* is -1 the value of *margin* is used for *spacing* .

## QHBoxLayout::QHBoxLayout ( QLayout * parentLayout, int spacing = -1, const char * name = 0 )

Constructs a new horizontal box called name *name* and adds it to *parentLayout* .

The *spacing* is the default number of pixels between neighboring children. If *spacing* is -1, this QHBoxLayout will inherit its parent's spacing().

## QHBoxLayout::QHBoxLayout ( int spacing = -1, const char * name = 0 )

Constructs a new horizontal box called name *name* . You must add it to another layout.

The *spacing* is the default number of pixels between neighboring children. If *spacing* is -1, this QHBoxLayout will inherit its parent's spacing().

## QHBoxLayout::~QHBoxLayout ()

Destroys this box layout.

The layout's widgets aren't destroyed.

## See Also

**[http://doc.trolltech.com/qhboxlayout.html](http://doc.trolltech.com/qhboxlayout.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qhboxlayout.3qt) and the Qt version (3.3.8).