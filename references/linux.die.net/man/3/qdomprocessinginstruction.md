---
title: qdomprocessinginstruction(3) - Linux man page
source: "https://linux.die.net/man/3/qdomprocessinginstruction"
---

# qdomprocessinginstruction(3) - Linux man page

## Name

QDomProcessingInstruction - Represents an XML processing instruction

## Synopsis

All the functions in this class are reentrant when Qt is built with thread support.</p>

#include <qdom.h>

Inherits QDomNode.

**Public Members**

**QDomProcessingInstruction** ()
**QDomProcessingInstruction** ( const QDomProcessingInstruction & x )
**QDomProcessingInstruction & operator=** ( const QDomProcessingInstruction & x )
**~QDomProcessingInstruction** ()
**virtual QString target** () const
**virtual QString data** () const
**virtual void setData** ( const QString & d )
**virtual QDomNode::NodeType nodeType** () const
**virtual bool isProcessingInstruction** () const

## Description

The QDomProcessingInstruction class represents an XML processing instruction.

Processing instructions are used in XML to keep processor-specific information in the text of the document.

The content of the processing instruction is retrieved with data() and set with setData(). The processing instruction's target is retrieved with target().

For further information about the Document Object Model see [http://www.w3.org/TR/REC-DOM-Level-1/](http://www.w3.org/TR/REC-DOM-Level-1/) and [http://www.w3.org/TR/DOM-Level-2-Core/](http://www.w3.org/TR/DOM-Level-2-Core/). For a more general introduction of the DOM implementation see the QDomDocument documentation.

See also XML.

## Member Function Documentation

## QDomProcessingInstruction::QDomProcessingInstruction ()

Constructs an empty processing instruction. Use QDomDocument::createProcessingInstruction() to create a processing instruction with content.

## QDomProcessingInstruction::QDomProcessingInstruction ( const QDomProcessingInstruction & x )

Constructs a copy of *x* .

The data of the copy is shared (shallow copy): modifying one node will also change the other. If you want to make a deep copy, use cloneNode().

## QDomProcessingInstruction::~QDomProcessingInstruction ()

Destroys the object and frees its resources.

## QString QDomProcessingInstruction::data () const [virtual]

Returns the content of this processing instruction.

See also setData() and target().

## bool QDomProcessingInstruction::isProcessingInstruction () const [virtual]

Returns TRUE.

Reimplemented from QDomNode.

## QDomNode::NodeType QDomProcessingInstruction::nodeType () const [virtual]

Returns ProcessingInstructionNode.

Reimplemented from QDomNode.

## QDomProcessingInstruction & QDomProcessingInstruction::operator= ( const QDomProcessingInstruction & x )

Assigns *x* to this processing instruction.

The data of the copy is shared (shallow copy): modifying one node will also change the other. If you want to make a deep copy, use cloneNode().

## void QDomProcessingInstruction::setData ( const QString & d ) [virtual]

Sets the data contained in the processing instruction to *d* .

See also data().

## QString QDomProcessingInstruction::target () const [virtual]

Returns the target of this processing instruction.

See also data().

## See Also

**[http://doc.trolltech.com/qdomprocessinginstruction.html](http://doc.trolltech.com/qdomprocessinginstruction.html) [http://www.trolltech.com/faq/tech.html](http://www.trolltech.com/faq/tech.html)**

## Copyright

Copyright 1992-2007 Trolltech ASA, [http://www.trolltech.com](http://www.trolltech.com/). See the license file included in the distribution for a complete license statement.

## Author

Generated automatically from the source code.

## Bugs

If you find a bug in Qt, please report it as described in **[http://doc.trolltech.com/bughowto.html](http://doc.trolltech.com/bughowto.html)** . Good bug reports help us to help you. Thank you.

The definitive Qt documentation is provided in HTML format; it is located at $QTDIR/doc/html and can be read using Qt Assistant or with a web browser. This man page is provided as a convenience for those users who prefer man pages, although this format is not officially supported by Trolltech.

If you find errors in this manual page, please report them to **[qt-bugs@trolltech.com](mailto:qt-bugs@trolltech.com)** . Please include the name of the manual page (qdomprocessinginstruction.3qt) and the Qt version (3.3.8).