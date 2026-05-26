---
title: mimepostcard(1) - Linux man page
source: "https://linux.die.net/man/1/mimepostcard"
---

# mimepostcard(1) - Linux man page

## Name

mimepostcard - send/output a multipart/alternative message

## Synopsis

Usage:

```
mimepostcard /path/to/some/graphic.jpg to@addr.com
```

You can point it at a .gif file as well. The special address "-" just causes the message to go to STDOUT .

## Description

This sends a mesasge both as HTML and plain text. I use "Data"; you would probably use "Path".

## Author

Eryq, [eryq@zeegee.com](mailto:eryq@zeegee.com)