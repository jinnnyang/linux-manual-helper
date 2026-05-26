---
title: wxprintdialog(3) - Linux man page
source: "https://linux.die.net/man/3/wxprintdialog"
---

# wxprintdialog(3) - Linux man page

## Name

wxPrintDialog - See external documentation: wxPrintDialog.

## Description

See external documentation: wxPrintDialog.

This class is derived (and can use functions) from:  
**wxDialog**  
**wxTopLevelWindow**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxPrintDialog()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new(Parent::wxWindow() (see module wxWindow)) -> wxPrintDialog()

> Equivalent to **new(Parent, [])** .

new(Parent::wxWindow() (see module wxWindow), X::term()) -> wxPrintDialog()

> See external documentation.  
> Alternatives:
> 
> *new(Parent::wxWindow:wxWindow(), [Option]) -> wxPrintDialog()*  
> Option = {data, wxPrintDialogData:wxPrintDialogData()}
> 
> *new(Parent::wxWindow:wxWindow(), Data::wxPrintData:wxPrintData()) -> wxPrintDialog()*

getPrintDialogData(This::wxPrintDialog()) -> wxPrintDialogData() (see module wxPrintDialogData)

> See external documentation.

getPrintDC(This::wxPrintDialog()) -> wxDC() (see module wxDC)

> See external documentation.

destroy(This::wxPrintDialog()) -> ok

> Destroys this object, do not use object again

## Authors

<>