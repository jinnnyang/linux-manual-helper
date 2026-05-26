---
title: "igawk(1): gawk with include files - Linux man page"
source: "https://linux.die.net/man/1/igawk"
---

# igawk(1) - Linux man page

## Name

igawk - gawk with include files

## Synopsis

**igawk** [ all *gawk* options ] **-f** *program-file* [ **--** ] file ...  
**igawk** [ all *gawk* options ] [ **--** ] *program-text* file ...

## Description

*Igawk* is a simple shell script that adds the ability to have ''include files'' to ***[gawk](https://linux.die.net/man/1/gawk)** (1)* .

AWK programs for *igawk* are the same as for *gawk* , except that, in addition, you may have lines like

> **@include getopt.awk**

in your program to include the file **getopt.awk** from either the current directory or one of the other directories in the search path.

## Options

See ***[gawk](https://linux.die.net/man/1/gawk)** (1)* for a full description of the AWK language and the options that *gawk* supports.

## Examples

```
cat << EOF > test.awk
@include getopt.awk

BEGIN {
    while (getopt(ARGC, ARGV, "am:q") != -1)
        ...
}
EOF

igawk -f test.awk
```

## See Also

***[gawk](https://linux.die.net/man/1/gawk)** (1)*

*Effective AWK Programming* , Edition 1.0, published by the Free Software Foundation, 1995.

## Author

Arnold Robbins ( **[arnold@skeeve.com](mailto:arnold@skeeve.com)** ).