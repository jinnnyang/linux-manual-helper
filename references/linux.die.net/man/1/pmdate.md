---
title: "pmdate(1): offset date - Linux man page"
source: "https://linux.die.net/man/1/pmdate"
---

# pmdate(1) - Linux man page

## Name

**pmdate** - display an offset date

## Synopsis

**pmdate** [ *offset* ... ] *format*

## Description

**pmdate** displays the current date and/or time, with an optional offset.

An *offset* is specified with a leading sign (''+'' or ''-''), followed by an integer value, followed by one of the following ''scale'' specifiers;

S

seconds

M

minutes

H

hours

d

days

m

months

y

years
The output *format* follows the same rules as for **[date](https://linux.die.net/man/1/date)** (1) and **[strftime](https://linux.die.net/man/3/strftime)** (3).

For example, the following will display the date a week ago as DDMMYYYY;
: pmdate -7d %d%m%Y

## Pcp Environment

Environment variables with the prefix **PCP_** are used to parameterize the file and directory names used by PCP. On each installation, the file */etc/pcp.conf* contains the local values for these variables. The **$PCP_CONF** variable may be used to specify an alternative configuration file, as described in **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4).

## See Also

**[date](https://linux.die.net/man/1/date)** (1), **[strftime](https://linux.die.net/man/3/strftime)** (3), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4) and **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4).