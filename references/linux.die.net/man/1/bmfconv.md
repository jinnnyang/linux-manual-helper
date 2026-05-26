---
title: "bmfconv(1): Database converter for bmf - Linux man page"
source: "https://linux.die.net/man/1/bmfconv"
---

# bmfconv(1) - Linux man page

## Name

bmfconv - Database converter for bmf

## Synopsis

```
bmfconv  [-f fmt] [-d db] [-e] [-i] [-v] [-h]
```

## Description

bmfconv converts bmf token databases between the supported formats. It can import flat text files into databases and export databases into flat text files.

PLEASE NOTE that the text files used in import and export operations are read and written in the current directory.

## Options

**-f fmt** Specify database format. Supported formats are "db" for libdb and "mysql" for MySQL.

**-d db** Specify database name.

**-e** Export the database to text files.

**-i** Import the database from text files.

**-v** Display version information.

**-h** Display usage information.

## Return Values

0 if conversion succeeds, nonzero if conversion fails.

## Files

*goodlist.txt*

: Text file for import or export of good tokens.

*spamlist.txt*
: Text file for import or export of spam tokens.

## Bugs

Should be more robust.

## Author

Tom Marshall <[tommy@tig-grr.com](mailto:tommy@tig-grr.com)>. bmfconv is a part of the bmf package.