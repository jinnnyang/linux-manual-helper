---
title: htsslpass(1) - Linux man page
source: "https://linux.die.net/man/1/htsslpass"
---

# htsslpass(1) - Linux man page

## Name

htsslpass - prompt for SSL private key passwords

## Synopsis

**htsslpass**

## Description

The **htsslpass** program is used to prompt for SSL private key passwords mod_ssl; it can be configured as an SSLPassPhraseDialog pipe filter in the mod_ssl configuration, */etc/httpd/conf.d/ssl.conf* .

The program write any input from stdin to */dev/tty* , and writes any input from */dev/tty* to stdout. If no input is received after five minutes, the program times out.

## Diagnostics

Exit status is 0 on success or non-zero otherwise.

## Files

*/dev/tty* , */etc/httpd/conf.d/ssl.conf*