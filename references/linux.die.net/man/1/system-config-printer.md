---
title: "system-config-printer(1): configure CUPS server - Linux man page"
source: "https://linux.die.net/man/1/system-config-printer"
---

# system-config-printer(1) - Linux man page

## Name

system-config-printer - configure a CUPS server

## Synopsis

**system-config-printer** [[--configure-printer= *printer* ] | [--choose-driver= *printer* ] | [--print-test-page= *printer* ] | [--debug]]

## Description

**system-config-printer** configures a CUPS server. It uses the CUPS API (bound to Python with pycups) to do this. The communication with the server is performed using IPP. As a result, it is equally able to configure a remote CUPS server as a local one.

## Options

**--help**

: Display a short usage message.

**--configure-printer=** *printer*
: Show the named printer on start-up.

**--choose-driver=** *printer*
: Show the named printer on start-up and display the "choose driver" dialog.

**--print-test-page=** *printer*
: Show the named printer on start-up and print a test page to it.

**--debug**
: Enable debugging output.

## Author

**Tim Waugh** <[twaugh@redhat.com](mailto:twaugh@redhat.com)>

: Author.