---
title: qstyleplugin(3) - Linux man page
source: "https://linux.die.net/man/3/qstyleplugin"
---

# qstyleplugin(3) - Linux man page

## Name

QStylePlugin - Abstract base for custom QStyle plugins

## Synopsis

#include <qstyleplugin.h>

**Public Members**

**QStylePlugin** ()
**~QStylePlugin** ()
**virtual QStringList keys** () const = 0
**virtual QStyle * create** ( const QString & key ) = 0

## Description

The QStylePlugin class provides an abstract base for custom QStyle plugins.

The style plugin is a simple plugin interface that makes it easy to create custom styles that can be loaded dynamically into applications with a QStyleFactory.

Writing a style plugin is achieved by subclassing this base class, reimplementing the pure virtual functions keys() and create(), and exporting the class with the Q_EXPORT_PLUGIN macro. See the plugins documentation for an example.

See also Plugins.

## Member Function Documentation

## QStylePlugin::QStylePlugin ()

Constructs a style plugin. This is invoked automatically by the Q_EXPORT_PLUGIN macro.

## QStylePlugin::~QStylePlugin ()

Destroys the style plugin.

You never have to call this explicitly. Qt destroys a plugin automatically when it is no longer used.

## QStyle * QStylePlugin::create ( const QString & key ) [pure virtual]

Creates and returns a QStyle object for the style key *key* . The style key is usually the class name of the required style.

See also keys().

## QStringList QStylePlugin::keys () const [pure virtual]

Returns the list of style keys this plugin supports.

These keys are usually the class names of the custom styles that are implemented in the plugin.

See also create().

## See Also

**[http://doc.trolltech.com/qstyleplugin.html](http://doc.trolltech.com/qstyleplugin.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qstyleplugin.3qt) and the Qt version (3.3.8).