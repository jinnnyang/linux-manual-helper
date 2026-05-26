---
title: qwheelevent(3) - Linux man page
source: "https://linux.die.net/man/3/qwheelevent"
---

# qwheelevent(3) - Linux man page

## Name

QWheelEvent - Parameters that describe a wheel event

## Synopsis

#include <qevent.h>

Inherits QEvent.

**Public Members**

**QWheelEvent** ( const QPoint & pos, int delta, int state, Orientation orient = Vertical )
**QWheelEvent** ( const QPoint & pos, const QPoint & globalPos, int delta, int state, Orientation orient = Vertical )
**int delta** () const
**const QPoint & pos** () const
**const QPoint & globalPos** () const
**int x** () const
**int y** () const
**int globalX** () const
**int globalY** () const
**ButtonState state** () const
**Orientation orientation** () const
**bool isAccepted** () const
**void accept** ()
**void ignore** ()

## Description

The QWheelEvent class contains parameters that describe a wheel event.

Wheel events are sent to the widget under the mouse, and if that widget does not handle the event they are sent to the focus widget. The rotation distance is provided by delta(). The functions pos() and globalPos() return the mouse pointer location at the time of the event.

A wheel event contains a special accept flag that indicates whether the receiver wants the event. You should call QWheelEvent::accept() if you handle the wheel event; otherwise it will be sent to the parent widget.

The QWidget::setEnable() function can be used to enable or disable mouse and keyboard events for a widget.

The event handler QWidget::wheelEvent() receives wheel events.

See also QMouseEvent, QWidget::grabMouse(), and Event Classes.

## Member Function Documentation

## QWheelEvent::QWheelEvent ( const QPoint & pos, int delta, int state, Orientation orient = Vertical )

Constructs a wheel event object.

The globalPos() is initialized to QCursor::pos(), i.e. *pos* , which is usually (but not always) right. Use the other constructor if you need to specify the global position explicitly. *delta* contains the rotation distance, *state* holds the keyboard modifier flags at the time of the event and *orient* holds the wheel's orientation.

See also pos(), delta(), and state().

## QWheelEvent::QWheelEvent ( const QPoint & pos, const QPoint & globalPos, int delta, int state, Orientation orient = Vertical )

Constructs a wheel event object. The position when the event occurred is given in *pos* and *globalPos* . *delta* contains the rotation distance, *state* holds the keyboard modifier flags at the time of the event and *orient* holds the wheel's orientation.

See also pos(), globalPos(), delta(), and state().

## void QWheelEvent::accept ()

Sets the accept flag of the wheel event object.

Setting the accept parameter indicates that the receiver of the event wants the wheel event. Unwanted wheel events are sent to the parent widget.

The accept flag is set by default.

See also ignore().

## int QWheelEvent::delta () const

Returns the distance that the wheel is rotated expressed in multiples or divisions of the *wheel delta* , which is currently defined to be 120. A positive value indicates that the wheel was rotated forwards away from the user; a negative value indicates that the wheel was rotated backwards toward the user.

The *wheel delta* constant was defined to be 120 by wheel mouse vendors to allow building finer-resolution wheels in the future, including perhaps a freely rotating wheel with no notches. The expectation is that such a device would send more messages per rotation but with a smaller value in each message.

## const QPoint & QWheelEvent::globalPos () const

Returns the global position of the mouse pointer *at the time of the event* . This is important on asynchronous window systems such as X11; whenever you move your widgets around in response to mouse events, globalPos() can differ a lot from the current pointer position QCursor::pos().

See also globalX() and globalY().

## int QWheelEvent::globalX () const

Returns the global x-position of the mouse pointer at the time of the event.

See also globalY() and globalPos().

## int QWheelEvent::globalY () const

Returns the global y-position of the mouse pointer at the time of the event.

See also globalX() and globalPos().

## void QWheelEvent::ignore ()

Clears the accept flag parameter of the wheel event object.

Clearing the accept parameter indicates that the event receiver does not want the wheel event. Unwanted wheel events are sent to the parent widget. The accept flag is set by default.

See also accept().

## bool QWheelEvent::isAccepted () const

Returns TRUE if the receiver of the event handles the wheel event; otherwise returns FALSE.

## Orientation QWheelEvent::orientation () const

Returns the wheel's orientation.

## const QPoint & QWheelEvent::pos () const

Returns the position of the mouse pointer, relative to the widget that received the event.

If you move your widgets around in response to mouse events, use globalPos() instead of this function.

See also x(), y(), and globalPos().

## ButtonState QWheelEvent::state () const

Returns the keyboard modifier flags of the event.

The returned value is ShiftButton, ControlButton, and AltButton OR'ed together.

## int QWheelEvent::x () const

Returns the x-position of the mouse pointer, relative to the widget that received the event.

See also y() and pos().

## int QWheelEvent::y () const

Returns the y-position of the mouse pointer, relative to the widget that received the event.

See also x() and pos().

## See Also

**[http://doc.trolltech.com/qwheelevent.html](http://doc.trolltech.com/qwheelevent.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qwheelevent.3qt) and the Qt version (3.3.8).