---
title: gnome-gmail(1) - Linux man page
source: "https://linux.die.net/man/1/gnome-gmail"
---

# gnome-gmail(1) - Linux man page

## Name

gnome-gmail - Integrate GMail into the GNOME desktop

## Synopsis

**gnome-gmail** [ *<mailto-URL>* ]

## Description

The **gnome-gmail** script opens a GMail page on the default web browser, with a message composed according to the supplied RFC2368 *mailto:* URL. This script is used to support GMail as a GNOME Preferred Application for email.

## Options

A *mailto:* URL. The 'To', 'CC', 'BCC', 'Subject', and 'Body' fields are supported. If the argument is not well formed, it is assumed to be the recipient. If no argument is supplied, a default GMail page is opened.

## See Also

***[setoomailer](https://linux.die.net/man/1/setoomailer)** (1)*

## Bugs

No known bugs.

## Author

David Steele ([daves@users.sourceforge.net](mailto:daves@users.sourceforge.net))