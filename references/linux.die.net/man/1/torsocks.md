---
title: torsocks(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/torsocks"
---

# torsocks(1) - Linux man page

## Name

**torsocks** - Shell wrapper to simplify the use of the ***[torsocks](https://linux.die.net/man/8/torsocks)** (8)* library to transparently allow an application to use a SOCKS proxy. Basically a renamed, patched tsocks.

## Synopsis

**torsocks** [application [application's arguments]]  
or **torsocks** [on|off|--shell]  
or **torsocks**

## Description

**torsocks** is a wrapper between the torsocks library and the application what you would like to run socksified.

## Summary

By default, torsocks will assume that it should connect to the SOCKS proxy running at 127.0.0.1 on port 9050. This is the default address and port for Tor's socks server on most installations.

In order to use a configuration file, you must set the environment variable TORSOCKS_CONF_FILE with the location of the file.

If TORSOCKS_CONF_FILE is not set, torsocks will attempt to read the configuration file at /etc/torsocks.conf. If that file cannot be read, torsocks will use sensible defaults for most Tor installations, i.e. it will assume that you want to use a SOCKS proxy running at 127.0.0.1 (localhost) on port 9050.

For further information on configuration, see *****[torsocks.conf](https://linux.die.net/man/5/torsocks.conf)** (5)*** **.**

## Options

**[application** [application's arguments]]
: run the application as specified with the environment (LD_PRELOAD) set such that ***[torsocks](https://linux.die.net/man/8/torsocks)** (8)* will transparently proxy SOCKS connections in that program

**[on|off]**
: this option adds or removes ***[torsocks](https://linux.die.net/man/8/torsocks)** (8)* from the LD_PRELOAD environment variable. When ***[torsocks](https://linux.die.net/man/8/torsocks)** (8)* is in this variable all executed applications are automatically socksified. If you want to use this function, you HAVE to source the shell script from yours, like this: "source /usr/bin/torsocks" or ". /usr/bin/torsocks"  
  Example:  
  ". torsocks on" -- add the torsocks lib to LD_PRELOAD  
  ". torsocks off" -- remove the torsocks lib from LD_PRELOAD

**[show|sh]**
: show the current value of the LD_PRELOAD variable

**[--shell]**
: create a new shell with LD_PRELOAD including ***[torsocks](https://linux.die.net/man/8/torsocks)** (8)* .

## Author

This script was created by Tamas SZERB <[toma@rulez.org](mailto:toma@rulez.org)> for the debian package of tsocks. It (along with this manual page) have since been adapted into the torsocks project and modified.

## Referenced By

**[torify](https://linux.die.net/man/1/torify)** (1), **[usewithtor](https://linux.die.net/man/1/usewithtor)** (1) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKwJkFhuL7IUfq7bYQR-Wjo&pixel=true) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTRwQeriFgfRue0qxbI1quNX0y2JEi-dW7IaIW9Abxpn3sAaUiKcoNKQ8UQwrWOAs4kIPqJ4Fk7W-GMYXmobn23lGUqwg)