---
title: rmtemplate_gis(1) - Linux man page
source: "https://linux.die.net/man/1/rmtemplate_gis"
---

# rmtemplate_gis(1) - Linux man page

## Name

rmtemplate_gis - Delete Postgis template in a PostgreSQL server.

## Syntax

rmtemplate_gis [ *option* ]

## Description

This program deletes a template database Postgis.  
It requires to be run by root, or by PostgreSQL superuser (postgres), or by a dba, or by the cluster owner, or by the database owner.  
PostgreSQL should be running.

## Options

For default values see below.
**--template=** < *templatedb* >
: Set template name to be < *templatedb* >

Envirunment variable: *TEMPLATEDB* .
**--dba=** < *dba_name* >
: DBA is required to perform template database building.

Envirunment variable: *DBAUSER* .
**--help**
: Output help information and exit.

## Environment

**TEMPLATEDB**
: If $ **TEMPLATEDB** is set, its value is used as the default template name.

**DBAUSER**
: If $ **DBAUSER** is set, its value is used as the default DBA for removing the template.

## Files

The environment variables for template_gis creation, removal and usage may be stored in files, as follows:

**/etc/default/postgis**
: will designate default values for the whole system.

**$HOME/.postgis/profile**
: will designate the values used by the current user by default. Beware, this is the current SYSTEM user, not the dba or the database owner to become. As those values are more user specific, they supersede the ones in the system default file for the current user.

## Notes

The order of precedence of the variables definition:

1. **..**
2. Command line options. **.**
3. Environment variables. **.**
4. The user specific profile file.
5. The system wide default file.

   **The builtin (hardwired) values are not a good choice.**

   ## Examples

   To run this program the standard way, you can simply type:

   # **rmtemplate_gis**

   Alternatively you can specify also a template name to delete:

   # **rmtemplate_gis --template=template_postgis**

   ## Authors

   Alex Bodnaru <[alexbodn@012.net.il](mailto:alexbodn@012.net.il)>  
   Roberto Boati <[roberto.boati@gmail.com](mailto:roberto.boati@gmail.com)>

   ## See Also

   ***[createdb.postgis](https://linux.die.net/man/1/createdb.postgis)** (1)* , ***[mktemplate_gis](https://linux.die.net/man/1/mktemplate_gis)** (1)*