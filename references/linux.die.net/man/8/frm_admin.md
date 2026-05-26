---
title: frm_admin(8) - Linux man page
source: "https://linux.die.net/man/8/frm_admin"
---

# frm_admin(8) - Linux man page

## Name

frm_admin - administer file residency parameters

## Synopsis

```
frm_admin  [ options ] [ command  [ cmdopts ]]
```

## Description

The **frm_admin** utility displays and alters data server space attributes associated with file residency. These attributes are used by the **frm_purged** , **frm_xfrd** , and **xrootd** daemons to manage file residency. Usage synopsis can be displayed by typing " **frm_admin -h** ". Complete HTML documentation can be found at

[http://xrootd.org/doc/prod/frm_config.htm](http://xrootd.org/doc/prod/frm_config.htm)

## Notes

Documentation for all components associated with **frm_admin** can be found at [http://xrootd.org/docs.html](http://xrootd.org/docs.html)

## Diagnostics

Configuration errors yield an error message and a non-zero exit status.

## License

License terms can be displayed by typing " **xrootd -H** ".

## Support Level

The **frm_admin** command is supported by the xrootd collaboration. Contact information can be found at

[http://xrootd.org/contact.html](http://xrootd.org/contact.html)