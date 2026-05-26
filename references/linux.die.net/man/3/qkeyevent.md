---
title: "qkeyevent(3): Describes key event - Linux man page"
source: "https://linux.die.net/man/3/qkeyevent"
---

# qkeyevent(3) - Linux man page

## Name

QKeyEvent - Describes a key event

## Synopsis

#include <qevent.h>

Inherits QEvent.

**Public Members**

**QKeyEvent** ( Type type, int key, int ascii, int state, const QString & text = QString::null, bool autorep = FALSE, ushort count = 1 )
**int key** () const
**int ascii** () const
**ButtonState state** () const
**ButtonState stateAfter** () const
**bool isAccepted** () const
**QString text** () const
**bool isAutoRepeat** () const
**int count** () const
**void accept** ()
**void ignore** ()

## Description

The QKeyEvent class contains describes a key event.

Key events occur when a key is pressed or released when a widget has keyboard input focus.

A key event contains a special accept flag that indicates whether the receiver wants the key event. You should call QKeyEvent::ignore() if the key press or release event is not handled by your widget. A key event is propagated up the parent widget chain until a widget accepts it with QKeyEvent::accept() or an event filter consumes it. Key events for multi media keys are ignored by default. You should call QKeyEvent::accept() if your widget handles those events.

The QWidget::setEnable() function can be used to enable or disable mouse and keyboard events for a widget.

The event handlers QWidget::keyPressEvent() and QWidget::keyReleaseEvent() receive key events.

See also QFocusEvent, QWidget::grabKeyboard(), and Event Classes.

## Member Function Documentation

## QKeyEvent::QKeyEvent ( Type type, int key, int ascii, int state, const QString & text = QString::null, bool autorep = FALSE, ushort count = 1 )

Constructs a key event object.

The *type* parameter must be QEvent::KeyPress or QEvent::KeyRelease. If *key* is 0 the event is not a result of a known key (e.g. it may be the result of a compose sequence or keyboard macro). *ascii* is the ASCII code of the key that was pressed or released. *state* holds the keyboard modifiers. *text* is the Unicode text that the key generated. If *autorep* is TRUE, isAutoRepeat() will be TRUE. *count* is the number of single keys.

The accept flag is set to TRUE.

## void QKeyEvent::accept ()

Sets the accept flag of the key event object.

Setting the accept parameter indicates that the receiver of the event wants the key event. Unwanted key events are sent to the parent widget.

The accept flag is set by default.

See also ignore().

## int QKeyEvent::ascii () const

Returns the ASCII code of the key that was pressed or released. We recommend using text() instead.

See also text().

Example: picture/picture.cpp.

## int QKeyEvent::count () const

Returns the number of single keys for this event. If text() is not empty, this is simply the length of the string.

See also QWidget::setKeyCompression().

## void QKeyEvent::ignore ()

Clears the accept flag parameter of the key event object.

Clearing the accept parameter indicates that the event receiver does not want the key event. Unwanted key events are sent to the parent widget.

The accept flag is set by default.

See also accept().

## bool QKeyEvent::isAccepted () const

Returns TRUE if the receiver of the event wants to keep the key; otherwise returns FALSE

## bool QKeyEvent::isAutoRepeat () const

Returns TRUE if this event comes from an auto-repeating key and FALSE if it comes from an initial key press.

Note that if the event is a multiple-key compressed event that is partly due to auto-repeat, this function could return either TRUE or FALSE indeterminately.

## int QKeyEvent::key () const

Returns the code of the key that was pressed or released.

See Qt::Key for the list of keyboard codes. These codes are independent of the underlying window system.

A value of either 0 or Key_unknown means that the event is not the result of a known key (e.g. it may be the result of a compose sequence or a keyboard macro, or due to key event compression).

See also QWidget::setKeyCompression().

Example: fileiconview/qfileiconview.cpp.

## ButtonState QKeyEvent::state () const

Returns the keyboard modifier flags that existed immediately before the event occurred.

The returned value is ShiftButton, ControlButton, AltButton and MetaButton OR'ed together.

See also stateAfter().

Example: fileiconview/qfileiconview.cpp.

## ButtonState QKeyEvent::stateAfter () const

Returns the keyboard modifier flags that existed immediately after the event occurred.

**Warning:** This function cannot be trusted.

See also state().

## QString QKeyEvent::text () const

Returns the Unicode text that this key generated. The text returned migth be empty, which is the case when pressing or releasing modifying keys as Shift, Control, Alt and Meta. In these cases key() will contain a valid value.

See also QWidget::setKeyCompression().

## See Also

**[http://doc.trolltech.com/qkeyevent.html](http://doc.trolltech.com/qkeyevent.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qkeyevent.3qt) and the Qt version (3.3.8).