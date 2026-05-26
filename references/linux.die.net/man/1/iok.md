---
title: iok(1) - Linux man page
source: "https://linux.die.net/man/1/iok"
---

# iok(1) - Linux man page

## Name

**iok** - Indic Onscreen Keyboard

## Synopsis

**iok** [ **-a** ] [ **-h** ] [ **-n** *LANGCODE* ]

## Description

Indic Onscreen Keyboard currently shows Inscript keymaps for 13  
Indian languages. The languages are Assamese, Bengali, Gujarati, Hindi, Kannada, Maithili, Marathi, Malayalam, Punjabi, Oriya, Sindhi, Tamil, Telugu.

Using drop down menu you can select any of above supported  
Indian language.Drop down menu listing depends on available inscript keymaps at location /usr/share/m17n/. You can then start directly clicking on keys appearing in iok graphical interface. It will not only show you characters for English keys on your QWERTY keyboard from selected inscript keymap but also allows you to send those characters to currently active window.

To see menus and combo box in iok UI, use "iok -a" command. To start iok in any indic language use "iok -n <LANGCODE>" e.g. for Hindi use "iok -n hi".

This project is available at [http://fedorahosted.org/iok/](http://fedorahosted.org/iok/) or [http://iok.sourceforge.net](http://iok.sourceforge.net/)

## Options

**-a**
: It shows the menus and combo box in iok UI

**-h**
: It show the help

**-n** *LANGCODE*
: In the place of LANGCODE to specify a particular language code. Shows IOK UI for that particular language.

## Author

Suji A <[suji87.msc@gmail.com](mailto:suji87.msc@gmail.com)> , Parag <[pnemade@fedoraproject.org](mailto:pnemade@fedoraproject.org)>