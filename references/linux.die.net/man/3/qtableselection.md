---
title: qtableselection(3) - Linux man page
source: "https://linux.die.net/man/3/qtableselection"
---

# qtableselection(3) - Linux man page

## Name

QTableSelection - Access to a selected area in a QTable

## Synopsis

#include <qtable.h>

**Public Members**

**QTableSelection** ()
**QTableSelection** ( int start_row, int start_col, int end_row, int end_col )
**void init** ( int row, int col )
**void expandTo** ( int row, int col )
**bool operator==** ( const QTableSelection & s ) const
**bool operator!=** ( const QTableSelection & s ) const
**int topRow** () const
**int bottomRow** () const
**int leftCol** () const
**int rightCol** () const
**int anchorRow** () const
**int anchorCol** () const
**int numRows** () const
**int numCols** () const
**bool isActive** () const
**bool isEmpty** () const

## Description

The QTableSelection class provides access to a selected area in a QTable.

The selection is a rectangular set of cells in a QTable. One of the rectangle's cells is called the anchor cell; this is the cell that was selected first. The init() function sets the anchor and the selection rectangle to exactly this cell; the expandTo() function expands the selection rectangle to include additional cells.

There are various access functions to find out about the area: anchorRow() and anchorCol() return the anchor's position; leftCol(), rightCol(), topRow() and bottomRow() return the rectangle's four edges. All four are part of the selection.

A newly created QTableSelection is inactive -- isActive() returns FALSE. You must use init() and expandTo() to activate it.

See also QTable, QTable::addSelection(), QTable::selection(), QTable::selectCells(), QTable::selectRow(), QTable::selectColumn(), and Advanced Widgets.

## Member Function Documentation

## QTableSelection::QTableSelection ()

Creates an inactive selection. Use init() and expandTo() to activate it.

## QTableSelection::QTableSelection ( int start_row, int start_col, int end_row, int end_col )

Creates an active selection, starting at *start_row* and *start_col* , ending at *end_row* and *end_col* .

## int QTableSelection::anchorCol () const

Returns the anchor column of the selection.

See also anchorRow() and expandTo().

## int QTableSelection::anchorRow () const

Returns the anchor row of the selection.

See also anchorCol() and expandTo().

## int QTableSelection::bottomRow () const

Returns the bottom row of the selection.

See also topRow(), leftCol(), and rightCol().

## void QTableSelection::expandTo ( int row, int col )

Expands the selection to include cell *row* , *col* . The new selection rectangle is the bounding rectangle of *row* , *col* and the previous selection rectangle. After calling this function the selection is active.

If you haven't called init(), this function does nothing.

See also init() and isActive().

## void QTableSelection::init ( int row, int col )

Sets the selection anchor to cell *row* , *col* and the selection to only contain this cell. The selection is not active until expandTo() is called.

To extend the selection to include additional cells, call expandTo().

See also isActive().

## bool QTableSelection::isActive () const

Returns whether the selection is active or not. A selection is active after init() *and* expandTo() have been called.

## bool QTableSelection::isEmpty () const

Returns whether the selection is empty or not.

See also numRows() and numCols().

## int QTableSelection::leftCol () const

Returns the left column of the selection.

See also topRow(), bottomRow(), and rightCol().

## int QTableSelection::numCols () const

Returns the number of columns in the selection.

See also numRows().

## int QTableSelection::numRows () const

Returns the number of rows in the selection.

See also numCols().

## bool QTableSelection::operator!= ( const QTableSelection & s ) const

Returns TRUE if *s* does not include the same cells as the selection; otherwise returns FALSE.

## bool QTableSelection::operator== ( const QTableSelection & s ) const

Returns TRUE if *s* includes the same cells as the selection; otherwise returns FALSE.

## int QTableSelection::rightCol () const

Returns the right column of the selection.

See also topRow(), bottomRow(), and leftCol().

## int QTableSelection::topRow () const

Returns the top row of the selection.

See also bottomRow(), leftCol(), and rightCol().

## See Also

**[http://doc.trolltech.com/qtableselection.html](http://doc.trolltech.com/qtableselection.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qtableselection.3qt) and the Qt version (3.3.8).