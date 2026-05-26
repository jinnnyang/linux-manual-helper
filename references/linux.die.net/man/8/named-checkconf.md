---
title: named-checkconf(8) - Linux man pagetemu
source: "https://linux.die.net/man/8/named-checkconf"
---

# named-checkconf(8) - Linux man page

## Name

named-checkconf - named configuration file syntax checking tool

## Synopsis

**named-checkconf** [ **-h** ] [ **-v** ] [ **-j** ] [ **-t** *directory* ] {filename} [ **-p** ] [ **-z** ]

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJN7WbDWK3W58S5rMkLcywc&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

**named-checkconf** checks the syntax, but not the semantics, of a **named** configuration file. The file is parsed and checked for syntax errors, along with all files included by it. If no file is specified, */etc/named.conf* is read by default.

Note: files that **named** reads in separate parser contexts, such as *rndc.key* and *bind.keys* , are not automatically read by **named-checkconf** . Configuration errors in these files may cause **named** to fail to run, even if **named-checkconf** was successful. **named-checkconf** can be run on these files explicitly, however.

## Options

-h

: Print the usage summary and exit.

-t *directory*
: Chroot to *directory* so that include directives in the configuration file are processed as if run by a similarly chrooted named.

-v
: Print the version of the **named-checkconf** program and exit.

-p
: Print out the *named.conf* and included files in canonical form if no errors were detected.

-z
: Perform a test load of all master zones found in *named.conf* .

-j
: When loading a zonefile read the journal if it exists.

filename
: The name of the configuration file to be checked. If not specified, it defaults to */etc/named.conf* .

## Return Values

**named-checkconf** returns an exit status of 1 if errors were detected and 0 otherwise.

## See Also

**[named](https://linux.die.net/man/8/named)** (8), **[named-checkzone](https://linux.die.net/man/8/named-checkzone)** (8), BIND 9 Administrator Reference Manual.

## Author

Internet Systems Consortium

## Copyright

Copyright © 2004, 2005, 2007, 2009 Internet Systems Consortium, Inc. ("ISC")  
Copyright © 2000-2002 Internet Software Consortium.

## Referenced By

**[named.conf](https://linux.die.net/man/5/named.conf)** (5)