---
title: defncopy(1) - Linux man page
source: "https://linux.die.net/man/1/defncopy"
---

# defncopy(1) - Linux man page

## Name

**defncopy** - extract procedures and views from a Microsoft server.

## Synopsis

```
defncopy  [ -U   username ] [ -P   password ] [ -S   server ] [ -D   database ]
[ -i   input_file ] [ -o   output_file ] [ -v ]
[owner.]object_name [[owner.]object_name...]
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&

**defncopy** is a utility program distributed with FreeTDS. It replaces a similar program of the same name distributed by Sybase.

**defncopy** reads the text of a stored procedure or view, and writes a script suitable for recreating the procedure or view. For tables, it reads the output of sp_help and constructs a CREATE TABLE statement, complete with CREATE INDEX, too.

## Objects

**owner**

is optional if you or the *database* owner is the owner of the procedure/view being copied.
**object_name**
: is the name of the system object you wish to extract.

## Options

**-U** *username*

: *database server* login name.

**-P** *password*
: *database server password* .

**-S** *server*
: *database server* to which to connect.

**-D** *database*
: *database* to use. Optional if the procedure/view being extracted is in your default *database* .

**-i** *input_file*
: a script to apply to the *database* . Not currently implemented.

**-o** *output_file*
: a file to hold the script, defaults to standard output.

**-v**

Show version information and copyright notice.

## Notes

**defncopy** is a filter; it reads from standard input, writes to standard output, and writes errors to standard error. The **-i** and **-o** options override these, of course.

**defncopy** makes use of the db-lib API provided by FreeTDS. This API is of course also available to application developers.

## Exit Status

**defncopy** exits 0 on success, and >0 if the *server* cannot process the query.

**defncopy** will report any errors returned by the *server* , but will continue processing.

## History

**defncopy** first appeared in FreeTDS 0.63.

## Authors

The **defncopy** utility was written by James K. Lowden <[jklowden@schemamania.org](mailto:jklowden@schemamania.org)>

## Bugs

Works only with Microsoft servers and ancient Sybase servers.

Does not create primary keys.

Many options are defined by Sybase that this version does not implement. Feel free to correct this situation.

In theory, **defncopy** could apply/produce DDL for any system object, but at present only tables, procedures and views are supported, and only for extraction.

## Referenced By

**[datacopy](https://linux.die.net/man/1/datacopy)** (1)