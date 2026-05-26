---
title: pidgin(3) - Linux man page
source: "https://linux.die.net/man/3/pidgin"
---

# pidgin(3) - Linux man page

## Name

Pidgin - Perl extension for the Pidgin instant messenger.

## Synopsis

```
use Pidgin;
```

## Abstract

```
This module provides the interface for using perl scripts as plugins in
Pidgin, with access to the Pidgin Gtk interface functions.
```

## Description

This module provides the interface for using perl scripts as plugins in Pidgin, with access to the Pidgin Gtk interface functions. With this, developers can write perl scripts that can be loaded in Pidgin as plugins. The script can interact with IMs, chats, accounts, the buddy list, pidgin signals, and more.

The API for the perl interface is very similar to that of the Pidgin C API , which can be viewed at [http://developer.pidgin.im/doxygen/](http://developer.pidgin.im/doxygen/) or in the header files in the Pidgin source tree.

## Functions

## SEE ALSO Pidgin C API documentation - [http://developer.pidgin.im/doxygen/](http://developer.pidgin.im/doxygen/)

The Pidgin perl module.

Pidgin website - [http://pidgin.im/](http://pidgin.im/)

## Author

Etan Reisner, <[deryni@gmail.com](mailto:deryni@gmail.com)>

## Copyright And License

Copyright 2006 by Etan Reisner