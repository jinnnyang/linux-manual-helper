---
title: "xrdp.ini(5): config file for xrdp - Linux man page"
source: "https://linux.die.net/man/5/xrdp.ini"
---

# xrdp.ini(5) - Linux man page

## Name

**xrdp.ini** - Configuration file for ***[xrdp](https://linux.die.net/man/8/xrdp)** (8)*

## Description

This is the man page for **xrdp.ini** , ***[xrdp](https://linux.die.net/man/8/xrdp)** (8)* configuration file. It is composed by a number of sections, each one composed by a section name, enclosed by square brackets, folowed by a list of *<parameter>* = *<value>* lines.

**xrdp.ini** is contains a **[Globals]** section, which sets some global configuration settings for ***[xrdp](https://linux.die.net/man/8/xrdp)** (8)* , and one or more "connection" sections which contain the info on which services ***[xrdp](https://linux.die.net/man/8/xrdp)** (8)* can connect to.

All options and values (except for file names and paths) are case insensitive, and are described in detail below.

## Globals

The options to be specified in the **[Globals]** section are the following:
: 

**bitmap_cache** = *[0|1]*
: If set to **1** , **true** or **yes** this option enables bitmap caching in ***[xrdp](https://linux.die.net/man/8/xrdp)** (8)*

**bitmap_compression** = *[0|1]*
: If set to **1** , **true** or **yes** this option enables bitmap compression in ***[xrdp](https://linux.die.net/man/8/xrdp)** (8)*

## Connections

A connection section is made of a section name, enclosed in square brackets, and the following entries:
: 

**name** = *<session name>*
: The name displayed in ***[xrdp](https://linux.die.net/man/8/xrdp)** (8)* login window's combo box.

**lib** = *../vnc/libvnc.so*
: Sets the library to be used with this connection.

**username** = *<username>* | *ask*
: Specifies the username used for authenticating in the connection. If set to *ask* , user name should be provided in the login window.

**password** = *<password>* | *ask*
: Specifies the password used for authenticating in the connection. If set to *ask* , password should be provided in the login window.

**ip** = *127.0.0.1*
: Specifies the ip address of the host to connect to.

**port** = *<number>* | *-1*
: Specifies the port number to connect to. If set to *-1* , the default port for the specified library is used.

## Examples

This is an example **xrdp.ini** :

[Globals]  
bitmap_cache=yes

bitmap_compression=yes

[vnc1]  
name=sesman  
lib=../vnc/libvnc.so  
username=ask  
password=ask  
ip=127.0.0.1  
port=-1

## Files

${XRDP_CFG_DIR}/xrdp.ini

## See Also

***[xrdp](https://linux.die.net/man/8/xrdp)** (8) **[sesman](https://linux.die.net/man/8/sesman)** (8) **[sesrun](https://linux.die.net/man/8/sesrun)** (8) **[sesman.ini](https://linux.die.net/man/5/sesman.ini)** (5)*

for more info on **xrdp** see [http://xrdp.sf.net](http://xrdp.sf.net/)