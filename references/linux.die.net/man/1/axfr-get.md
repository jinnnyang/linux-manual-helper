---
title: axfr-get(1) - Linux man page
source: "https://linux.die.net/man/1/axfr-get"
---

# axfr-get(1) - Linux man page

## Synopsis

**axfr-get** [OPTIONS] <DOMAIN-NAME> <OUTFILE> <OUTFILE.TMP>

## Description

**axfr-get** is a DNS zone transfer client. It sends a zone transfer request in DNS-over-TCP format to descriptor 7, reads the result from descriptor 6 and saves the result in a file.

**axfr-get** performs the zone transfer for the given domain, and writes the result to file - OUTFILE.TMP in a format that can be used as input to **[tinydns-data](https://linux.die.net/man/1/tinydns-data)** (1). If the zone transfer completes successfully, axfr-get renames OUTFILE.TMP to OUTFILE.

## See

[http://cr.yp.to/djbdns/axfr-get.html](http://cr.yp.to/djbdns/axfr-get.html)

## Bugs

Report bugs to <[pj.pandit@yahoo.co.in](mailto:pj.pandit@yahoo.co.in)>

## Manual Author

Prasad J Pandit