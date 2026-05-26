---
title: mpxstats(8) - Linux man page
source: "https://linux.die.net/man/8/mpxstats"
---

# mpxstats(8) - Linux man page

## Name

mpxstats - Multiplexing Monitor Statistics daemon

## Synopsis

```
mpxstats  [ options ]  -p   port
```

## Description

The **mpxstats** daemon multiplexes xrootd and cmsd monitoring data streams into a single sequential format suitable for ingestion by a monitoring agent (e.g. ganglia, MonaLisa, nagios, etc.). Usage synopsis can be displayed by typing " **mpxstats** ". Complete HTML documentation can be found at

[http://xrootd.org/doc/prod/xrd_monitoring.htm](http://xrootd.org/doc/prod/xrd_monitoring.htm)

## Notes

Documentation for all components associated with **mpxstats** can be found at [http://xrootd.org/docs.html](http://xrootd.org/docs.html)

## Diagnostics

Errors yield an error message and a non-zero exit status. The program never exits upon success. Use the kill command to terminate the program.

## License

License terms can be displayed by typing " **xrootd -H** ".

## Support Level

The **mpxstats** daemon is supported by the xrootd collaboration. Contact information can be found at

[http://xrootd.org/contact.html](http://xrootd.org/contact.html)