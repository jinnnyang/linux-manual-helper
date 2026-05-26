---
title: qmousedriverfactory(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/qmousedriverfactory"
---

# qmousedriverfactory(3) - Linux man page

## Name

QMouseDriverFactory - Creates QWSMouseHandler objects for Qt/Embedded

## Synopsis

#include <qmousedriverfactory_qws.h>

**Static Public Members**

<li class=fn>QStringList **keys** () <li class=fn>QWSMouseHandler * **create** ( const QString & key, const QString & device )

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBlyn9CmS79aVYAXR0k7UOQ&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/de1db43bbe1da28857a848372333e735.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/de1db43bbe1da28857a848372333e735.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/5b5e3822feec402c827881fe61c9cd8e-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/5b5e3822feec402c827881fe61c9cd8e-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSYtroGtkV7GxltqzGNYYvU9fkw2kPHU4t1BA8yUc_CmfPvj26oyCYIoQsNA4qSv1f4zuXcAyhSD33ey7AVBr8A6RzaVw)

The QMouseDriverFactory class creates QWSMouseHandler objects for Qt/Embedded.

The graphics driver factory creates a QWSMouseHandler object for a given key with QMouseDriverFactory::create(key).

The drivers are either built-in or dynamically loaded from a driver plugin (see QMouseDriverPlugin).

This class is only available in Qt/Embedded.

QMouseDriverFactory::keys() returns a list of valid keys.

## Member Function Documentation

## QWSMouseHandler * QMouseDriverFactory::create ( const QString & key, const QString & device ) [static]

Creates a QWSMouseHandler object that matches *key* and uses device *device* . This is either a built-in driver, or a driver from a driver plugin.

See also keys().

## QStringList QMouseDriverFactory::keys () [static]

Returns the list of keys this factory can create drivers for.

See also create().

## See Also

**[http://doc.trolltech.com/qmousedriverfactory.html](http://doc.trolltech.com/qmousedriverfactory.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qmousedriverfactory.3qt) and the Qt version (3.3.8).