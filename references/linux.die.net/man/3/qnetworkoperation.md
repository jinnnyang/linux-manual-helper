---
title: qnetworkoperation(3) - Linux man page
source: "https://linux.die.net/man/3/qnetworkoperation"
---

# qnetworkoperation(3) - Linux man page

## Name

QNetworkOperation - Common operations for network protocols

## Synopsis

#include <qnetworkprotocol.h>

Inherits QObject.

**Public Members**

**QNetworkOperation** ( QNetworkProtocol::Operation operation, const QString & arg0, const QString & arg1, const QString & arg2 )
**QNetworkOperation** ( QNetworkProtocol::Operation operation, const QByteArray & arg0, const QByteArray & arg1, const QByteArray & arg2 )
**~QNetworkOperation** ()
**void setState** ( QNetworkProtocol::State state )
**void setProtocolDetail** ( const QString & detail )
**void setErrorCode** ( int ec )
**void setArg** ( int num, const QString & arg )
**void setRawArg** ( int num, const QByteArray & arg )
**QNetworkProtocol::Operation operation** () const
**QNetworkProtocol::State state** () const
**QString arg** ( int num ) const
**QByteArray rawArg** ( int num ) const
**QString protocolDetail** () const
**int errorCode** () const
**void free** ()

## Description

The QNetworkOperation class provides common operations for network protocols.

An object is created to describe the operation and the current state for each operation that a network protocol should process.

For a detailed description of the Qt Network Architecture and how to implement and use network protocols in Qt, see the Qt Network Documentation.

See also QNetworkProtocol and Input/Output and Networking.

## Member Function Documentation

## QNetworkOperation::QNetworkOperation ( QNetworkProtocol::Operation operation, const QString & arg0, const QString & arg1, const QString & arg2 )

Constructs a network operation object. *operation* is the type of the operation, and *arg0* , *arg1* and *arg2* are the first three arguments of the operation. The state is initialized to QNetworkProtocol::StWaiting.

See also QNetworkProtocol::Operation and QNetworkProtocol::State.

## QNetworkOperation::QNetworkOperation ( QNetworkProtocol::Operation operation, const QByteArray & arg0, const QByteArray & arg1, const QByteArray & arg2 )

Constructs a network operation object. *operation* is the type of the operation, and *arg0* , *arg1* and *arg2* are the first three raw data arguments of the operation. The state is initialized to QNetworkProtocol::StWaiting.

See also QNetworkProtocol::Operation and QNetworkProtocol::State.

## QNetworkOperation::~QNetworkOperation ()

Destructor.

## QString QNetworkOperation::arg ( int num ) const

Returns the operation's *num* -th argument. If this argument was not already set, an empty string is returned.

Example: network/networkprotocol/nntp.cpp.

## int QNetworkOperation::errorCode () const

Returns the error code for the last error that occurred.

## void QNetworkOperation::free ()

Sets this object to delete itself when it hasn't been used for one second.

Because QNetworkOperation pointers are passed around a lot the QNetworkProtocol generally does not have enough knowledge to delete these at the correct time. If a QNetworkProtocol doesn't need an operation any more it will call this function instead.

Note: you should never need to call the method yourself.

## QNetworkProtocol::Operation QNetworkOperation::operation () const

Returns the type of the operation.

## QString QNetworkOperation::protocolDetail () const

Returns a detailed error message for the last error. This must have been set using setProtocolDetail().

## QByteArray QNetworkOperation::rawArg ( int num ) const

Returns the operation's *num* -th raw data argument. If this argument was not already set, an empty bytearray is returned.

## void QNetworkOperation::setArg ( int num, const QString & arg )

Sets the network operation's *num* -th argument to *arg* .

## void QNetworkOperation::setErrorCode ( int ec )

Sets the error code to *ec* .

If the operation failed, the protocol should set an error code to describe the error in more detail. If possible, one of the error codes defined in QNetworkProtocol should be used.

See also setProtocolDetail() and QNetworkProtocol::Error.

## void QNetworkOperation::setProtocolDetail ( const QString & detail )

If the operation failed, the error message can be specified as *detail* .

## void QNetworkOperation::setRawArg ( int num, const QByteArray & arg )

Sets the network operation's *num* -th raw data argument to *arg* .

## void QNetworkOperation::setState ( QNetworkProtocol::State state )

Sets the *state* of the operation object. This should be done by the network protocol during processing; at the end it should be set to QNetworkProtocol::StDone or QNetworkProtocol::StFailed, depending on success or failure.

See also QNetworkProtocol::State.

## QNetworkProtocol::State QNetworkOperation::state () const

Returns the state of the operation. You can determine whether an operation is still waiting to be processed, is being processed, has been processed successfully, or failed.

## See Also

**[http://doc.trolltech.com/qnetworkoperation.html](http://doc.trolltech.com/qnetworkoperation.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qnetworkoperation.3qt) and the Qt version (3.3.8).