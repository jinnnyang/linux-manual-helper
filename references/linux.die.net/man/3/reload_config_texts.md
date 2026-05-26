---
title: reload_config_texts(3) - Linux man page
source: "https://linux.die.net/man/3/reload_config_texts"
---

# reload_config_texts(3) - Linux man page

## Name

reload_config_texts - Reloads translated strings returned by get_config_text(). Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void reload_config_texts(const char *new_language);**

## Description

Reloads the translated strings returned by get_config_text(). This is useful to switch to another language in your program at runtime. If you want to modify the '[system]' language configuration variable yourself, or you have switched configuration files, you will want to pass NULL to just reload whatever language is currently selected. Or you can pass a string containing the two letter code of the language you desire to switch to, and the function will modify the language variable. After you call this function, the previously returned pointers of get_config_text() will be invalid. Example:

```
...
/* The user selects French from a language choice menu. */
reload_config_texts("FR");
```

## See Also

***[get_config_text](https://linux.die.net/man/3/get_config_text)** (3)* , ***[get_config_string](https://linux.die.net/man/3/get_config_string)** (3)*