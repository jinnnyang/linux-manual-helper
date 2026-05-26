---
title: frm_purged(8) - Linux man page
source: "https://linux.die.net/man/8/frm_purged"
---

# frm_purged(8) - Linux man page

## Name

frm_purged - File Residency Manager purge daemon

## Synopsis

```
frm_purged  [ options ] [ parameters ]
```

## Description

The **frm_purged** daemon automatically removes disk resident files based on a set of local rules. It is part of the File Residency Manager software suite. Usage synopsis can be displayed by typing " **frm_purged -h** ". Complete HTML documentation can be found at

[http://xrootd.org/doc/prod/frm_config.htm](http://xrootd.org/doc/prod/frm_config.htm)

## Notes

Documentation for all components associated with **frm_purged** can be found at [http://xrootd.org/docs.html](http://xrootd.org/docs.html)

## Diagnostics

Configuration errors yield an error message and a non-zero exit status. The program never exits upon success. Use the kill command or "/etc/init.d/frm_purged stop" to terminate the program.

## License

License terms can be displayed by typing " **xrootd -H** ".

## Support Level

The **frm_purged** daemon is supported by the xrootd collaboration. Contact information can be found at

[http://xrootd.org/contact.html](http://xrootd.org/contact.html)