---
title: wxprogressdialog(3) - Linux man page
source: "https://linux.die.net/man/3/wxprogressdialog"
---

# wxprogressdialog(3) - Linux man page

## Name

wxProgressDialog - See external documentation: wxProgressDialog.

## Description

See external documentation: wxProgressDialog.

This class is derived (and can use functions) from:  
**wxDialog**  
**wxTopLevelWindow**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxProgressDialog()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new(Title::string(), Message::string()) -> wxProgressDialog()

> Equivalent to **new(Title, Message, [])** .

new(Title::string(), Message::string(), Options::[Option]) -> wxProgressDialog()

> Types:
> : 
>   Option = {maximum, integer()} | {parent, wxWindow() (see module wxWindow)} | {style, integer()}

> See external documentation.

resume(This::wxProgressDialog()) -> ok

> See external documentation.

update(This::wxProgressDialog()) -> ok

> See external documentation.

update(This::wxProgressDialog(), Value::integer()) -> bool()

> Equivalent to **update(This, Value, [])** .

update(This::wxProgressDialog(), Value::integer(), Options::[Option]) -> bool()

> Types:
> : 
>   Option = {newmsg, string()}

> See external documentation.

destroy(This::wxProgressDialog()) -> ok

> Destroys this object, do not use object again

## Authors

<>