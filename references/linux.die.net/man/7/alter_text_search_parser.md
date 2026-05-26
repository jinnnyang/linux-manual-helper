---
title: alter_text_search_parser(7) - Linux man page
source: "https://linux.die.net/man/7/alter_text_search_parser"
---

# alter_text_search_parser(7) - Linux man page

## Name

ALTER TEXT SEARCH PARSER - change the definition of a text search parser

## Synopsis

```
ALTER TEXT SEARCH PARSER  name  RENAME TO  newname
```

## Description

**ALTER TEXT SEARCH PARSER** changes the definition of a text search parser. Currently, the only supported functionality is to change the parser's name.

You must be a superuser to use **ALTER TEXT SEARCH PARSER** .

## Parameters

*name*

The name (optionally schema-qualified) of an existing text search parser.
*newname*
: The new name of the text search parser.

## Compatibility

There is no **ALTER TEXT SEARCH PARSER** statement in the SQL standard.

## See Also

CREATE TEXT SEARCH PARSER [ **[create_text_search_parser](https://linux.die.net/man/7/create_text_search_parser)** (7)], DROP TEXT SEARCH PARSER [ **[drop_text_search_parser](https://linux.die.net/man/7/drop_text_search_parser)** (7)]