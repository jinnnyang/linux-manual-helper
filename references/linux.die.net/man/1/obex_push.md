---
title: obex_push(1) - Linux man page
source: "https://linux.die.net/man/1/obex_push"
---

# obex_push(1) - Linux man page

## Name

obex_push - Push and Receive Files over the Bluetooth OBEX Push Channel

## Synopsis

obex_push *[* **<channel>** *] [* **<bdaddr> <filename>** *]*

## *Description*

obex_push can send and receive files over the Bluetooth OBEX Push Channel.

Link your bluetooth device with your computer.

You can see the SDP services with:

$ sdptool browse <bdaddr>

## Options

If no options are given, any files sent over bluetooth will be received over channel 10 and stored in /tmp.

If *<bdaddr>* and *<filename>* are given, the file will be send to the device specified with *<bdaddr>* .

*<channel>* - The bluetooth channel to use. Lookup the OBEX Push channel with sdptool browse <bdaddr>.
*<bdaddr>* - The bluetooth address <bdaddr> of the device to send to.
*<filename>* - The file to send.

## Author

Harald Hoyer *<[harald@redhat.com](mailto:harald@redhat.com)>*