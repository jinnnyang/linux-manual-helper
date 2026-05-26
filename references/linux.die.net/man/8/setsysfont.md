---
title: setsysfont(8) - Linux man page
source: "https://linux.die.net/man/8/setsysfont"
---

# setsysfont(8) - Linux man page

## Name

setsysfont - set console font according to /etc/sysconfig/i18n.

## Synopsis

**setsysfont**

## Description

**setsysfont** sets the console font for current virtual terminal. The font setting is read from /etc/sysconfig/i18n.

## Notes

**setsysfont** should not need to be called in normal practice, as the font is set on boot.

## Files

**/etc/sysconfig/i18n**

## See Also

**/usr/share/doc/initscripts-*/sysconfig.txt,** ***[unicode_start](https://linux.die.net/man/1/unicode_start)** (1)* , ***[setfont](https://linux.die.net/man/8/setfont)** (8)* , ***[consoletype](https://linux.die.net/man/1/consoletype)** (1)*