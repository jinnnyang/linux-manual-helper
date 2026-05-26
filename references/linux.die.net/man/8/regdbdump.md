---
title: regdbdump(8) - Linux man page
source: "https://linux.die.net/man/8/regdbdump"
---

# regdbdump(8) - Linux man page

## Name

regdbdump - parse and print out regulatory rules file

## Synopsis

**regdbdump** <path-to-regulatory.bin>

## Description

**regdbdump** can be used to parse the **regulatory.bin** file, the Linux wireless regulatory database used by **crda,** and print out its contents in human readable format. **regdbdump** will return non zero if the digital signature **regdbdump** was built with cannot verify the signature of the regulatory database. Should this happen unintentionally chances are your regulatory.bin file is corrupted or has been tampered with.

## See Also

**[regulatory.bin](https://linux.die.net/man/5/regulatory.bin)** (5) **[crda](https://linux.die.net/man/8/crda)** (8) **[iw](https://linux.die.net/man/8/iw)** (8)

**[http://wireless.kernel.org/en/developers/Regulatory/](http://wireless.kernel.org/en/developers/Regulatory/)**