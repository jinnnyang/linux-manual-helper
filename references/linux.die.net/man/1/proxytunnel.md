---
title: proxytunnel(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/proxytunnel"
---

# proxytunnel(1) - Linux man page

## Name

proxytunnel - program to tunnel a connection throught an standard HTTPS proxy.

## Synopsis

**proxytunnel** [ *options* ]

## Description

This manual page documents the **proxytunnel** command.

**proxytunnel** is a program that open a tunnel through a HTTPS proxy.

## Options

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEMEoPN_oYJTNeFFctprz0M8&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaThp9IXSYeY69wfqb6mmklCL3Q6f_hxWj8ifYcGoVbXZGH1rT5OHacrRbX0rqQTiUNd1gb5Ei3R6ccBS_HJn31HiaOr2Q)

This program follow the usual GNU command line syntax, with long options starting with two dashes ('-').

**-h, --help**
: Print help and exit.

**-V, --version**
: kPrint the version of the program and exit.

**-i, --inetd**
: Run from inetd. Default is off.

**-F STRING, --passfile=STRING**
: The file containing Username & Password to send to HTTPS proxy for authentification. This file uses the same format as .wgetrc, and so can use the credentials in common with wget. This option can be used to at least hide the password from anyone clever enough to use the 'ps' command.

**-p STRING, --proxy=STRING**
: The HTTPS Proxy host:port combo to connect to.

**-P STRING, --proxyauth=STRING**
: The credentials (user:pass) to use for local **HTTP** (S) proxy authentication.

**-d STRING, --dest=STRING**
: The destination host:port to built the tunnel to.

**-r STRING, --remproxy=STRING**
: The second-level proxy host:port to connect to.

**-R STRING, --remproxyauth=STRING**
: The credentials (user:pass) to use for remote **HTTP** (S) proxy authentication.

**-v, --verbose**
: Turn on verbosity. Default is off.

**-q, --quiet**
: Suppress messages. Default is off.

## Notes

To use this program with OpenSSH to connect to a host somewhere, create a $HOME/.ssh/config file with the following content:

Host foobar

ProtocolKeepAlives 30

ProxyCommand /usr/bin/proxytunnel -p proxy.customer.com:8080 -u user -s password -d mybox.athome.nl:443

If your proxy doesn't require the username and password for using it, you can skip these options.

If you want to run proxytunnel from inetd add the '--inetd' option.

Most HTTPS proxies do not allow access to ports other than 443 (HTTPS) and 563 (SNEWS), so some hacking is necessary to start the SSH daemon on the required port. (On the server side add an extra Port statement in the sshd_config file)

## Author

This manual page was written by Loïc Le Guyader <[loic.leguyader@laposte.net](mailto:loic.leguyader@laposte.net)>, for the Debian GNU/Linux system (but may be used by others).