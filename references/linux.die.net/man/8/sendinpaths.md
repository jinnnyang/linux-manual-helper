---
title: sendinpaths(8) - Linux man page
source: "https://linux.die.net/man/8/sendinpaths"
---

# sendinpaths(8) - Linux man page

## Name

sendinpaths - Send Usenet Path statistics via e-mail

## Synopsis

**sendinpaths** [ **-n** ]

## Description

**sendinpaths** checks *pathlog* /path for **ninpaths** dump files, finds dump files generated in the past 30 days, makes sure they are valid by running **ninpaths** on each one and making sure the exit status is zero, and passes them to **ninpaths** to generate a cumulative report. That report is mailed to the e-mail addresses configured at the beginning of this script (by default "[pathsurvey@top1000.org](mailto:pathsurvey@top1000.org)" and "[top1000@anthologeek.net](mailto:top1000@anthologeek.net)").

When finished, **sendinpaths** deletes all dump files in *pathlog* /path that are older than 14 days (configurable at the beginning of the script).

For more information on how to set up **ninpaths** , see **[ninpaths](https://linux.die.net/man/8/ninpaths)** (8).

## Options

**-n**

Don't e-mail the report; instead, just print it to standard output. Don't delete old dump files.

## See Also

**[ninpaths](https://linux.die.net/man/8/ninpaths)** (8)

## History

**sendinpaths** was written by Olaf Titz <[olaf@bigred.inka.de](mailto:olaf@bigred.inka.de)>.