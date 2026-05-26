---
title: "edoc_lib(3): Utility functions for EDoc - Linux man page"
source: "https://linux.die.net/man/3/edoc_lib"
---

# edoc_lib(3) - Linux man page

## Name

edoc_lib - Utility functions for EDoc.

## Description

Utility functions for EDoc.

## Data Types

> *edoc_env()* :
> 
> Environment information needed by EDoc for generating references. The data representation is not documented.

*proplist() = property() (see module proplists)* :

## Exports

get_doc_env(App, Packages, Modules, Options::proplist()) -> edoc_env()

> Types:
> : 
>   App = [] | atom()  
>   Packages = [atom()]  
>   Modules = [atom()]  
>   [term()]

> Creates an environment data structure used by parts of EDoc for generating references, etc. See **edoc:run/3** for a description of the options *file_suffix* , *app_default* and *doc_path* .
> 
> *See also:* **edoc:get_doc/3** , **edoc_extract:source/4** .

## See Also

**edoc**

## Authors

Richard Carlsson <[carlsson.richard@gmail.com](mailto:carlsson.richard@gmail.com)>