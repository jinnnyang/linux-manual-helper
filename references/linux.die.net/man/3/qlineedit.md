---
title: "qlineedit(3): One-line text editor - Linux man page"
source: "https://linux.die.net/man/3/qlineedit"
---

# qlineedit(3) - Linux man page

## Name

QLineEdit - One-line text editor

## Synopsis

#include <qlineedit.h>

Inherits QFrame.

**Public Members**

**QLineEdit** ( QWidget * parent, const char * name = 0 )
**QLineEdit** ( const QString & contents, QWidget * parent, const char * name = 0 )
**QLineEdit** ( const QString & contents, const QString & inputMask, QWidget * parent, const char * name = 0 )
**~QLineEdit** ()
**QString text** () const
**QString displayText** () const
**int maxLength** () const
**bool frame** () const
**enum EchoMode** { Normal, NoEcho, Password }
**EchoMode echoMode** () const
**bool isReadOnly** () const
**const QValidator * validator** () const
**virtual QSize sizeHint** () const
**virtual QSize minimumSizeHint** () const
**int cursorPosition** () const
**bool validateAndSet ( const QString & newText, int newPos, int newMarkAnchor, int newMarkDrag )** *(obsolete)*
**int alignment** () const
**void cursorLeft ( bool mark, int steps = 1 )** *(obsolete)*
**void cursorRight ( bool mark, int steps = 1 )** *(obsolete)*
**void cursorForward** ( bool mark, int steps = 1 )
**void cursorBackward** ( bool mark, int steps = 1 )
**void cursorWordForward** ( bool mark )
**void cursorWordBackward** ( bool mark )
**void backspace** ()
**void del** ()
**void home** ( bool mark )
**void end** ( bool mark )
**bool isModified** () const
**void clearModified** ()
**bool edited () const** *(obsolete)*
**void setEdited ( bool )** *(obsolete)*
**bool hasSelectedText** () const
**QString selectedText** () const
**int selectionStart** () const
**bool isUndoAvailable** () const
**bool isRedoAvailable** () const
**bool hasMarkedText () const** *(obsolete)*
**QString markedText () const** *(obsolete)*
**bool dragEnabled** () const
**QString inputMask** () const
**void setInputMask** ( const QString & inputMask )
**bool hasAcceptableInput** () const
**int characterAt ( int xpos, QChar * chr ) const** *(obsolete)*
**bool getSelection ( int * start, int * end )** *(obsolete)*

**Public Slots**

**virtual void setText** ( const QString & )
**virtual void selectAll** ()
**virtual void deselect** ()
**virtual void clearValidator** ()
**virtual void insert** ( const QString & newText )
**virtual void clear** ()
**virtual void undo** ()
**virtual void redo** ()
**virtual void setMaxLength** ( int )
**virtual void setFrame** ( bool )
**virtual void setEchoMode** ( EchoMode )
**virtual void setReadOnly** ( bool )
**virtual void setValidator** ( const QValidator * v )
**virtual void setSelection** ( int start, int length )
**virtual void setCursorPosition** ( int )
**virtual void setAlignment** ( int flag )
**virtual void cut** ()
**virtual void copy** () const
**virtual void paste** ()
**virtual void setDragEnabled** ( bool b )

**Signals**

**void textChanged** ( const QString & )
**void returnPressed** ()
**void lostFocus** ()
**void selectionChanged** ()

**Properties**

**bool acceptableInput** - whether the input satisfies the inputMask and the validator *(read only* **)**
**Alignment alignment** - the alignment of the line edit
**int cursorPosition** - the current cursor position for this line edit
**QString displayText** - the displayed text *(read only* **)**
**bool dragEnabled** - whether the lineedit starts a drag if the user presses and moves the mouse on some selected text
**EchoMode echoMode** - the line edit's echo mode
**bool edited - whether the line edit has been edited. Use modified instead** *(obsolete)*
**bool frame** - whether the line edit draws itself with a frame
**bool hasMarkedText - whether part of the text has been selected by the user. Use hasSelectedText instead** *(read only* **)** *(obsolete)*
**bool hasSelectedText** - whether there is any text selected *(read only* **)**
**QString inputMask** - the validation input mask
**QString markedText - the text selected by the user. Use selectedText instead** *(read only* **)** *(obsolete)*
**int maxLength** - the maximum permitted length of the text
**bool modified** - whether the line edit's contents has been modified by the user *(read only* **)**
**bool readOnly** - whether the line edit is read only
**bool redoAvailable** - whether redo is available *(read only* **)**
**QString selectedText** - the selected text *(read only* **)**
**QString text** - the line edit's text
**bool undoAvailable** - whether undo is available *(read only* **)**

**Protected Members**

**virtual void keyPressEvent** ( QKeyEvent * e )
**virtual QPopupMenu * createPopupMenu** ()
**void repaintArea ( int from, int to )** *(obsolete)*

## Description

The QLineEdit widget is a one-line text editor.

A line edit allows the user to enter and edit a single line of plain text with a useful collection of editing functions, including undo and redo, cut and paste, and drag and drop.

By changing the echoMode() of a line edit, it can also be used as a "write-only" field, for inputs such as passwords.

The length of the text can be constrained to maxLength(). The text can be arbitrarily constrained using a validator() or an inputMask(), or both.

A related class is QTextEdit which allows multi-line, rich-text editing.

You can change the text with setText() or insert(). The text is retrieved with text(); the displayed text (which may be different, see EchoMode) is retrieved with displayText(). Text can be selected with setSelection() or selectAll(), and the selection can be cut(), copy()ied and paste()d. The text can be aligned with setAlignment().

When the text changes the textChanged() signal is emitted; when the Return or Enter key is pressed the returnPressed() signal is emitted. Note that if there is a validator set on the line edit, the returnPressed() signal will only be emitted if the validator returns Acceptable.

By default, QLineEdits have a frame as specified by the Windows and Motif style guides; you can turn it off by calling setFrame(FALSE).

The default key bindings are described below. The line edit also provides a context menu (usually invoked by a right mouse click) that presents some of these editing options. <center>.nf

</center>

Any other key sequence that represents a valid character, will cause the character to be inserted into the line edit.

**[Image Omitted]**

**[Image Omitted]**

See also QTextEdit, QLabel, QComboBox, GUI Design Handbook: Field, Entry, and Basic Widgets.

**Member Type Documentation**

## QLineEdit::EchoMode

This enum type describes how a line edit should display its contents.

QLineEdit::Normal - Display characters as they are entered. This is the default.
QLineEdit::NoEcho - Do not display anything. This may be appropriate for passwords where even the length of the password should be kept secret.
QLineEdit::Password - Display asterisks instead of the characters actually entered.
See also echoMode and echoMode.

## Member Function Documentation

## QLineEdit::QLineEdit ( QWidget * parent, const char * name = 0 )

Constructs a line edit with no text.

The maximum text length is set to 32767 characters.

The *parent* and *name* arguments are sent to the QWidget constructor.

See also text and maxLength.

## QLineEdit::QLineEdit ( const QString & contents, QWidget * parent, const char * name = 0 )

Constructs a line edit containing the text *contents* .

The cursor position is set to the end of the line and the maximum text length to 32767 characters.

The *parent* and *name* arguments are sent to the QWidget constructor.

See also text and maxLength.

## QLineEdit::QLineEdit ( const QString & contents, const QString & inputMask, QWidget * parent, const char * name = 0 )

Constructs a line edit with an input *inputMask* and the text *contents* .

The cursor position is set to the end of the line and the maximum text length is set to the length of the mask (the number of mask characters and separators).

The *parent* and *name* arguments are sent to the QWidget constructor.

See also setMask() and text.

## QLineEdit::~QLineEdit ()

Destroys the line edit.

## int QLineEdit::alignment () const

Returns the alignment of the line edit. See the "alignment" property for details.

## void QLineEdit::backspace ()

If no text is selected, deletes the character to the left of the text cursor and moves the cursor one position to the left. If any text is selected, the cursor is moved to the beginning of the selected text and the selected text is deleted.

See also del().

## int QLineEdit::characterAt ( int xpos, QChar * chr ) const

**This function is obsolete.** It is provided to keep old source working. We strongly advise against using it in new code.

## void QLineEdit::clear () [virtual slot]

Clears the contents of the line edit.

## void QLineEdit::clearModified ()

Resets the modified flag to FALSE.

See also modified.

## void QLineEdit::clearValidator () [virtual slot]

This slot is equivalent to **setValidator** (0).

## void QLineEdit::copy () const [virtual slot]

Copies the selected text to the clipboard, if there is any, and if echoMode() is Normal.

See also cut() and paste().

## QPopupMenu * QLineEdit::createPopupMenu () [virtual protected]

This function is called to create the popup menu which is shown when the user clicks on the line edit with the right mouse button. If you want to create a custom popup menu, reimplement this function and return the popup menu you create. The popup menu's ownership is transferred to the caller.

## void QLineEdit::cursorBackward ( bool mark, int steps = 1 )

Moves the cursor back *steps* characters. If *mark* is TRUE each character moved over is added to the selection; if *mark* is FALSE the selection is cleared.

See also cursorForward().

## void QLineEdit::cursorForward ( bool mark, int steps = 1 )

Moves the cursor forward *steps* characters. If *mark* is TRUE each character moved over is added to the selection; if *mark* is FALSE the selection is cleared.

See also cursorBackward().

## void QLineEdit::cursorLeft ( bool mark, int steps = 1 )

**This function is obsolete.** It is provided to keep old source working. We strongly advise against using it in new code.

For compatibilty with older applications only. Use cursorBackward() instead.

See also cursorBackward().

## int QLineEdit::cursorPosition () const

Returns the current cursor position for this line edit. See the "cursorPosition" property for details.

## void QLineEdit::cursorRight ( bool mark, int steps = 1 )

**This function is obsolete.** It is provided to keep old source working. We strongly advise against using it in new code.

Use cursorForward() instead.

See also cursorForward().

## void QLineEdit::cursorWordBackward ( bool mark )

Moves the cursor one word backward. If *mark* is TRUE, the word is also selected.

See also cursorWordForward().

## void QLineEdit::cursorWordForward ( bool mark )

Moves the cursor one word forward. If *mark* is TRUE, the word is also selected.

See also cursorWordBackward().

## void QLineEdit::cut () [virtual slot]

Copies the selected text to the clipboard and deletes it, if there is any, and if echoMode() is Normal.

If the current validator disallows deleting the selected text, cut() will copy without deleting.

See also copy(), paste(), and setValidator().

## void QLineEdit::del ()

If no text is selected, deletes the character to the right of the text cursor. If any text is selected, the cursor is moved to the beginning of the selected text and the selected text is deleted.

See also backspace().

## void QLineEdit::deselect () [virtual slot]

Deselects any selected text.

See also setSelection() and selectAll().

## QString QLineEdit::displayText () const

Returns the displayed text. See the "displayText" property for details.

## bool QLineEdit::dragEnabled () const

Returns TRUE if the lineedit starts a drag if the user presses and moves the mouse on some selected text; otherwise returns FALSE. See the "dragEnabled" property for details.

## EchoMode QLineEdit::echoMode () const

Returns the line edit's echo mode. See the "echoMode" property for details.

## bool QLineEdit::edited () const

Returns TRUE if the line edit has been edited. Use modified instead; otherwise returns FALSE. See the "edited" property for details.

## void QLineEdit::end ( bool mark )

Moves the text cursor to the end of the line unless it is already there. If *mark* is TRUE, text is selected towards the last position; otherwise, any selected text is unselected if the cursor is moved.

See also home().

## bool QLineEdit::frame () const

Returns TRUE if the line edit draws itself with a frame; otherwise returns FALSE. See the "frame" property for details.

## bool QLineEdit::getSelection ( int * start, int * end )

**This function is obsolete.** It is provided to keep old source working. We strongly advise against using it in new code. use selectedText(), selectionStart()

## bool QLineEdit::hasAcceptableInput () const

Returns TRUE if the input satisfies the inputMask and the validator; otherwise returns FALSE. See the "acceptableInput" property for details.

## bool QLineEdit::hasMarkedText () const

Returns TRUE if part of the text has been selected by the user. Use hasSelectedText instead; otherwise returns FALSE. See the "hasMarkedText" property for details.

## bool QLineEdit::hasSelectedText () const

Returns TRUE if there is any text selected; otherwise returns FALSE. See the "hasSelectedText" property for details.

## void QLineEdit::home ( bool mark )

Moves the text cursor to the beginning of the line unless it is already there. If *mark* is TRUE, text is selected towards the first position; otherwise, any selected text is unselected if the cursor is moved.

See also end().

## QString QLineEdit::inputMask () const

Returns the validation input mask. See the "inputMask" property for details.

## void QLineEdit::insert ( const QString & newText ) [virtual slot]

Deletes any selected text, inserts *newText* , and validates the result. If it is valid, it sets it as the new contents of the line edit.

## bool QLineEdit::isModified () const

Returns TRUE if the line edit's contents has been modified by the user; otherwise returns FALSE. See the "modified" property for details.

## bool QLineEdit::isReadOnly () const

Returns TRUE if the line edit is read only; otherwise returns FALSE. See the "readOnly" property for details.

## bool QLineEdit::isRedoAvailable () const

Returns TRUE if redo is available; otherwise returns FALSE. See the "redoAvailable" property for details.

## bool QLineEdit::isUndoAvailable () const

Returns TRUE if undo is available; otherwise returns FALSE. See the "undoAvailable" property for details.

## void QLineEdit::keyPressEvent ( QKeyEvent * e ) [virtual protected]

Converts key press event *e* into a line edit action.

If Return or Enter is pressed and the current text is valid (or can be made valid by the validator), the signal returnPressed() is emitted.

The default key bindings are listed in the detailed description.

Reimplemented from QWidget.

## void QLineEdit::lostFocus () [signal]

This signal is emitted when the line edit has lost focus.

See also focus, QWidget::focusInEvent(), and QWidget::focusOutEvent().

## QString QLineEdit::markedText () const

Returns the text selected by the user. Use selectedText instead. See the "markedText" property for details.

## int QLineEdit::maxLength () const

Returns the maximum permitted length of the text. See the "maxLength" property for details.

## QSize QLineEdit::minimumSizeHint () const [virtual]

Returns a minimum size for the line edit.

The width returned is enough for at least one character.

Reimplemented from QWidget.

## void QLineEdit::paste () [virtual slot]

Inserts the clipboard's text at the cursor position, deleting any selected text, providing the line edit is not read-only.

If the end result would not be acceptable to the current validator, nothing happens.

See also copy() and cut().

## void QLineEdit::redo () [virtual slot]

Redoes the last operation if redo is available.

## void QLineEdit::repaintArea ( int from, int to ) [protected]

**This function is obsolete.** It is provided to keep old source working. We strongly advise against using it in new code.

Repaints all characters from *from* to *to* . If cursorPos is between from and to, ensures that cursorPos is visible.

## void QLineEdit::returnPressed () [signal]

This signal is emitted when the Return or Enter key is pressed. Note that if there is a validator() or inputMask() set on the line edit, the returnPressed() signal will only be emitted if the input follows the inputMask() and the validator() returns Acceptable.

Example: popup/popup.cpp.

## void QLineEdit::selectAll () [virtual slot]

Selects all the text (i.e. highlights it) and moves the cursor to the end. This is useful when a default value has been inserted because if the user types before clicking on the widget, the selected text will be deleted.

See also setSelection() and deselect().

## QString QLineEdit::selectedText () const

Returns the selected text. See the "selectedText" property for details.

## void QLineEdit::selectionChanged () [signal]

This signal is emitted whenever the selection changes.

See also hasSelectedText and selectedText.

## int QLineEdit::selectionStart () const

selectionStart() returns the index of the first selected character in the line edit or -1 if no text is selected.

See also selectedText.

## void QLineEdit::setAlignment ( int flag ) [virtual slot]

Sets the alignment of the line edit to *flag* . See the "alignment" property for details.

## void QLineEdit::setCursorPosition ( int ) [virtual slot]

Sets the current cursor position for this line edit. See the "cursorPosition" property for details.

## void QLineEdit::setDragEnabled ( bool b ) [virtual slot]

Sets whether the lineedit starts a drag if the user presses and moves the mouse on some selected text to *b* . See the "dragEnabled" property for details.

## void QLineEdit::setEchoMode ( EchoMode ) [virtual slot]

Sets the line edit's echo mode. See the "echoMode" property for details.

## void QLineEdit::setEdited ( bool )

Sets whether the line edit has been edited. Use modified instead. See the "edited" property for details.

## void QLineEdit::setFrame ( bool ) [virtual slot]

Sets whether the line edit draws itself with a frame. See the "frame" property for details.

## void QLineEdit::setInputMask ( const QString & inputMask )

Sets the validation input mask to *inputMask* . See the "inputMask" property for details.

## void QLineEdit::setMaxLength ( int ) [virtual slot]

Sets the maximum permitted length of the text. See the "maxLength" property for details.

## void QLineEdit::setReadOnly ( bool ) [virtual slot]

Sets whether the line edit is read only. See the "readOnly" property for details.

## void QLineEdit::setSelection ( int start, int length ) [virtual slot]

Selects text from position *start* and for *length* characters.

Note that this function sets the cursor's position to the end of the selection regardless of its current position.

See also deselect(), selectAll(), getSelection(), cursorForward(), and cursorBackward().

## void QLineEdit::setText ( const QString & ) [virtual slot]

Sets the line edit's text. See the "text" property for details.

## void QLineEdit::setValidator ( const QValidator * v ) [virtual slot]

Sets this line edit to only accept input that the validator, *v* , will accept. This allows you to place any arbitrary constraints on the text which may be entered.

If *v* == 0, setValidator() removes the current input validator. The initial setting is to have no input validator (i.e. any input is accepted up to maxLength()).

See also validator(), QIntValidator, QDoubleValidator, and QRegExpValidator.

Examples:

## QSize QLineEdit::sizeHint () const [virtual]

Returns a recommended size for the widget.

The width returned, in pixels, is usually enough for about 15 to 20 characters.

Example: addressbook/centralwidget.cpp.

## QString QLineEdit::text () const

Returns the line edit's text. See the "text" property for details.

## void QLineEdit::textChanged ( const QString & ) [signal]

This signal is emitted whenever the text changes. The argument is the new text.

Examples:

## void QLineEdit::undo () [virtual slot]

Undoes the last operation if undo is available. Deselects any current selection, and updates the selection start to the current cursor position.

## bool QLineEdit::validateAndSet ( const QString & newText, int newPos, int newMarkAnchor, int newMarkDrag )

**This function is obsolete.** It is provided to keep old source working. We strongly advise against using it in new code. Use setText(), setCursorPosition() and setSelection() instead.

## const QValidator * QLineEdit::validator () const

Returns a pointer to the current input validator, or 0 if no validator has been set.

See also setValidator().

Example: wizard/wizard.cpp.

**Property Documentation**

## bool acceptableInput

This property holds whether the input satisfies the inputMask and the validator.

Get this property's value with hasAcceptableInput().

See also inputMask and setValidator().

## Alignment alignment

This property holds the alignment of the line edit.

Possible Values are Qt::AlignAuto, Qt::AlignLeft, Qt::AlignRight and Qt::AlignHCenter.

Attempting to set the alignment to an illegal flag combination does nothing.

See also Qt::AlignmentFlags.

Set this property's value with setAlignment() and get this property's value with alignment().

## int cursorPosition

This property holds the current cursor position for this line edit.

Setting the cursor position causes a repaint when appropriate.

Set this property's value with setCursorPosition() and get this property's value with cursorPosition().

## QString displayText

This property holds the displayed text.

If EchoMode is Normal this returns the same as text(); if EchoMode is Password it returns a string of asterisks text().length() characters long, e.g. "******"; if EchoMode is NoEcho returns an empty string, "".

See also echoMode, text, and EchoMode.

Get this property's value with displayText().

## bool dragEnabled

This property holds whether the lineedit starts a drag if the user presses and moves the mouse on some selected text.

Set this property's value with setDragEnabled() and get this property's value with dragEnabled().

## EchoMode echoMode

This property holds the line edit's echo mode.

The initial setting is Normal, but QLineEdit also supports NoEcho and Password modes.

The widget's display and the ability to copy or drag the text is affected by this setting.

See also EchoMode and displayText.

Set this property's value with setEchoMode() and get this property's value with echoMode().

## bool edited

**This function is obsolete.** It is provided to keep old source working. We strongly advise against using it in new code.

This property holds whether the line edit has been edited. Use modified instead.

Set this property's value with setEdited() and get this property's value with edited().

## bool frame

This property holds whether the line edit draws itself with a frame.

If enabled (the default) the line edit draws itself inside a two-pixel frame, otherwise the line edit draws itself without any frame.

Set this property's value with setFrame() and get this property's value with frame().

## bool hasMarkedText

**This function is obsolete.** It is provided to keep old source working. We strongly advise against using it in new code.

This property holds whether part of the text has been selected by the user. Use hasSelectedText instead.

Get this property's value with hasMarkedText().

## bool hasSelectedText

This property holds whether there is any text selected.

hasSelectedText() returns TRUE if some or all of the text has been selected by the user; otherwise returns FALSE.

See also selectedText.

Get this property's value with hasSelectedText().

## QString inputMask

This property holds the validation input mask.

If no mask is set, inputMask() returns QString::null.

Sets the QLineEdit's validation mask. Validators can be used instead of, or in conjunction with masks; see setValidator().

Unset the mask and return to normal QLineEdit operation by passing an empty string ("") or just calling setInputMask() with no arguments.

The mask format understands these mask characters: <center>.nf

</center>

The mask consists of a string of mask characters and separators, optionally followed by a semi-colon and the character used for blanks: the blank characters are always removed from the text after editing. The default blank character is space.

Examples: <center>.nf

</center>

To get range control (e.g. for an IP address) use masks together with validators.

See also maxLength.

Set this property's value with setInputMask() and get this property's value with inputMask().

## QString markedText

**This function is obsolete.** It is provided to keep old source working. We strongly advise against using it in new code.

This property holds the text selected by the user. Use selectedText instead.

Get this property's value with markedText().

## int maxLength

This property holds the maximum permitted length of the text.

If the text is too long, it is truncated at the limit.

If truncation occurs any selected text will be unselected, the cursor position is set to 0 and the first part of the string is shown.

If the line edit has an input mask, the mask defines the maximum string length.

See also inputMask.

Set this property's value with setMaxLength() and get this property's value with maxLength().

## bool modified

This property holds whether the line edit's contents has been modified by the user.

The modified flag is never read by QLineEdit; it has a default value of FALSE and is changed to TRUE whenever the user changes the line edit's contents.

This is useful for things that need to provide a default value but do not start out knowing what the default should be (perhaps it depends on other fields on the form). Start the line edit without the best default, and when the default is known, if modified() returns FALSE (the user hasn't entered any text), insert the default value.

Calling clearModified() or setText() resets the modified flag to FALSE.

Get this property's value with isModified().

## bool readOnly

This property holds whether the line edit is read only.

In read-only mode, the user can still copy the text to the clipboard or drag-and-drop the text (if echoMode() is Normal), but cannot edit it.

QLineEdit does not show a cursor in read-only mode.

See also enabled.

Set this property's value with setReadOnly() and get this property's value with isReadOnly().

## bool redoAvailable

This property holds whether redo is available.

Get this property's value with isRedoAvailable().

## QString selectedText

This property holds the selected text.

If there is no selected text this property's value is QString::null.

See also hasSelectedText.

Get this property's value with selectedText().

## QString text

This property holds the line edit's text.

Note that setting this property clears the selection, clears the undo/redo history, moves the cursor to the end of the line and resets the modified property to FALSE. The text is not validated when inserted with setText().

The text is truncated to maxLength() length.

See also insert().

Set this property's value with setText() and get this property's value with text().

## bool undoAvailable

This property holds whether undo is available.

Get this property's value with isUndoAvailable().

## See Also

**[http://doc.trolltech.com/qlineedit.html](http://doc.trolltech.com/qlineedit.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qlineedit.3qt) and the Qt version (3.3.8).