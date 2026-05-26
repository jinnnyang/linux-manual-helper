---
title: qtextcodecplugin(3) - Linux man page
source: "https://linux.die.net/man/3/qtextcodecplugin"
---

# qtextcodecplugin(3) - Linux man page

## Name

QTextCodecPlugin - Abstract base for custom QTextCodec plugins

## Synopsis

All the functions in this class are reentrant when Qt is built with thread support.</p>

#include <qtextcodecplugin.h>

**Public Members**

**QTextCodecPlugin** ()
**~QTextCodecPlugin** ()
**virtual QStringList names** () const = 0
**virtual QTextCodec * createForName** ( const QString & name ) = 0
**virtual QValueList<int> mibEnums** () const = 0
**virtual QTextCodec * createForMib** ( int mib ) = 0

## Description

The QTextCodecPlugin class provides an abstract base for custom QTextCodec plugins.

The text codec plugin is a simple plugin interface that makes it easy to create custom text codecs that can be loaded dynamically into applications.

Writing a text codec plugin is achieved by subclassing this base class, reimplementing the pure virtual functions names(), createForName(), mibEnums() and createForMib(), and exporting the class with the Q_EXPORT_PLUGIN macro. See the Qt Plugins documentation for details.

See the IANA character-sets encoding file for more information on mime names and mib enums.

See also Plugins.

## Member Function Documentation

## QTextCodecPlugin::QTextCodecPlugin ()

Constructs a text codec plugin. This is invoked automatically by the Q_EXPORT_PLUGIN macro.

## QTextCodecPlugin::~QTextCodecPlugin ()

Destroys the text codec plugin.

You never have to call this explicitly. Qt destroys a plugin automatically when it is no longer used.

## QTextCodec * QTextCodecPlugin::createForMib ( int mib ) [pure virtual]

Creates a QTextCodec object for the mib enum *mib* .

(See the IANA character-sets encoding file for more information)

See also mibEnums().

## QTextCodec * QTextCodecPlugin::createForName ( const QString & name ) [pure virtual]

Creates a QTextCodec object for the codec called *name* .

See also names().

## QValueList<int> QTextCodecPlugin::mibEnums () const [pure virtual]

Returns the list of mib enums supported by this plugin.

See also createForMib().

## QStringList QTextCodecPlugin::names () const [pure virtual]

Returns the list of mime names supported by this plugin.

See also createForName().

## See Also

**[http://doc.trolltech.com/qtextcodecplugin.html](http://doc.trolltech.com/qtextcodecplugin.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qtextcodecplugin.3qt) and the Qt version (3.3.8).