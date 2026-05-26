---
title: mimedefang-util(1) - Linux man page
source: "https://linux.die.net/man/1/mimedefang-util"
---

# mimedefang-util(1) - Linux man page

## Name

mimedefang-util -- Utility script for message structure debugging

## Synopsis

```
# Print a "pretty" version of an input message
mimedefang-util --prettyprint < input.msg

# Print the message structure
mimedefang-util --structure < input.msg

# Parse and re-MIME the message
mimedefang-util --dump < input.msg
```

## Description

This script provides some debug tools formerly provided as part of mimedefang.pl

## Options

**--prettyprint**

: Parses a mail message from standard input and reformats it in a "pretty" format on standard output. All text/* parts are printed directly, and non-text parts are described without printing their content.

**--structure**
: Parses a mail message from standard input, and outputs a description of the MIME tree to standard output.

**--dump**
: Parses a mail message from standard input, and dumps the parsed message back out again to standard output.

**--help**
: This help

**--man**
: Full manpage

## License And Copyright

Copyright © 2010 Roaring Penguin Software Inc.

This program may be distributed under the terms of the GNU General Public License, Version 2, or (at your option) any later version.