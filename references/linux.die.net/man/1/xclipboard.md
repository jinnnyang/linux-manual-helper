---
title: "xclipboard(1): X clipboard client - Linux man pagetemutemu"
source: "https://linux.die.net/man/1/xclipboard"
---

# xclipboard(1) - Linux man page

## Name

xclipboard - X clipboard client

## Synopsis

**xclipboard** [ *-toolkitoption* ... ] [ **-w** ] [ **-nw** ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBrTYXgL29hB9QdjJcP1QM0&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

The *xclipboard* program is used to collect and display text selections that are sent to the CLIPBOARD by other clients. It is typically used to save CLIPBOARD selections for later use. It stores each CLIPBOARD selection as a separate string, each of which can be selected. Each time CLIPBOARD is asserted by another application, *xclipboard* transfers the contents of that selection to a new buffer and displays it in the text window. Buffers are never automatically deleted, so you'll want to use the delete button to get rid of useless items.

Since *xclipboard* uses a Text Widget to display the contents of the clipboard, text sent to the CLIPBOARD may be re-selected for use in other applications. *xclipboard* also responds to requests for the CLIPBOARD selection from other clients by sending the entire contents of the currently displayed buffer.

An *xclipboard* window has the following buttons across the top:

*quit*

When this button is pressed, *xclipboard* exits.

*delete*

When this button is pressed, the current buffer is deleted and the next one displayed.

*new*

Creates a new buffer with no contents. Useful in constructing a new CLIPBOARD selection by hand.

*save*

Displays a File Save dialog box. Pressing the Accept button saves the currently displayed buffer to the file specified in the text field.

*next*

Displays the next buffer in the list.
*previous*
: Displays the previous buffer.

## Options

The *xclipboard* program accepts all of the standard X Toolkit command line options as well as the following:

**-w**

This option indicates that lines of text that are too long to be displayed on one line in the clipboard should wrap around to the following lines.

**-nw**

This option indicates that long lines of text should not wrap around. This is the default behavior.

## Widgets

In order to specify resources, it is useful to know the hierarchy of the widgets which compose *xclipboard* . In the notation below, indentation indicates hierarchical structure. The widget class name is given first, followed by the widget instance name.

```
XClipboard  xclipboard
```

Form form

Command Quit

Command delete

Command new

Command Save

Command next

Command prev

Label index

Text text

TransientShell fileDialogShell

Dialog fileDialog

Label label

Command accept

Command cancel

Text value

TransientShell failDialogShell

Dialog failDialog

Label label

Command continue

## SENDING/RETRIEVING CLIPBOARD CONTENTS

Text is copied to the clipboard whenever a client asserts ownership of the **CLIPBOARD** selection. Text is copied from the clipboard whenever a client requests the contents of the **CLIPBOARD** selection. Examples of event bindings that a user may wish to include in a resource configuration file to use the clipboard are:

```
*VT100.Translations: #override \
```

<Btn3Up>:

select-end(CLIPBOARD) \n\

<Btn2Up>:

insert-selection(PRIMARY,CLIPBOARD) \n\

<Btn2Down>:

ignore ()

## See Also

**[x](https://linux.die.net/man/7/x)** (7), **[xcutsel](https://linux.die.net/man/1/xcutsel)** (1), **[xterm](https://linux.die.net/man/1/xterm)** (1), individual client documentation for how to make a selection and send it to the CLIPBOARD.

## Environment

**DISPLAY**

to get the default host and display number.
**XENVIRONMENT**
: to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.

## Files

*/usr/share/X11/app-defaults/XClipboard*

: specifies required resources

## Author

Ralph R. Swick, DEC/MIT Project Athena  
Chris D. Peterson, MIT X Consortium  
Keith Packard, MIT X Consortium

## Referenced By

**[xsel](https://linux.die.net/man/1/xsel)** (1) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBrTYXgL29hB9QdjJcP1QM0&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRIO0Wr39IVRtC2ogIuM8sqvjOQLBXBsY08QGMd5N4XvW3t1NOT8sHIVysbccxlX2qlbuaUWNfBBiuLe-5nK5JIYhEHnw)