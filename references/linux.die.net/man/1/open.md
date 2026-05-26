---
title: "open(1): open file in its default application - Linux man page"
source: "https://linux.die.net/man/1/open"
---

# open(1) - Linux man page

## Name

open - open file in its default application

**Synopsis**

open FILES...

**Description**

The open command is used to open a file in its default application. open is implemented using the xdg-open command if it exists, or else the mimedb command.

**Example**

open *.txt opens all the text files in the current directory using your system's default text editor.

## Referenced By

**[switchto](https://linux.die.net/man/1/switchto)** (1)