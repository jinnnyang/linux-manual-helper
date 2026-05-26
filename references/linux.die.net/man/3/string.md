---
title: "string(3): string operations - Linux man page"
source: "https://linux.die.net/man/3/string"
---

# string(3) - Linux man page

## Name

stpcpy, strcasecmp, strcat, strchr, strcmp, strcoll, strcpy, strcspn, strdup, strfry, strlen, strncat, strncmp, strncpy, strncasecmp, strpbrk, strrchr, strsep, strspn, strstr, strtok, strxfrm, index, rindex - string operations

## Synopsis

```
#include <strings.h>
int strcasecmp(const char *s1, const char *s2);
int strncasecmp(const char *s1, const char *s2, size_t n);
char *index(const char *s, int c);
char *rindex(const char *s, int c);
#include <string.h>
char *stpcpy(char *dest, const char *src);
char *strcat(char *dest, const char *src);
char *strchr(const char *s, int c);
int strcmp(const char *s1, const char *s2);
int strcoll(const char *s1, const char *s2);
char *strcpy(char *dest, const char *src);
size_t strcspn(const char *s, const char *reject);
char *strdup(const char *s);
char *strfry(char *string);
size_t strlen(const char *s);
char *strncat(char *dest, const char *src, size_t n);
int strncmp(const char *s1, const char *s2, size_t n);
char *strncpy(char *dest, const char *src, size_t n);
char *strpbrk(const char *s, const char *accept);
char *strrchr(const char *s, int c);
char *strsep(char **stringp, const char *delim);
size_t strspn(const char *s, const char *accept);
char *strstr(const char *haystack, const char *needle);
char *strtok(char *s, const char *delim);
size_t strxfrm(char *dest, const char *src, size_t n);
```

## Description

The string functions perform string operations on null-terminated strings. See the individual man pages for descriptions of each function.

## See Also

***[index](https://linux.die.net/man/3/index)** (3)* , ***[rindex](https://linux.die.net/man/3/rindex)** (3)* , ***[stpcpy](https://linux.die.net/man/3/stpcpy)** (3)* , ***[strcasecmp](https://linux.die.net/man/3/strcasecmp)** (3)* , ***[strcat](https://linux.die.net/man/3/strcat)** (3)* , ***[strchr](https://linux.die.net/man/3/strchr)** (3)* , ***[strcmp](https://linux.die.net/man/3/strcmp)** (3)* , ***[strcoll](https://linux.die.net/man/3/strcoll)** (3)* , ***[strcpy](https://linux.die.net/man/3/strcpy)** (3)* , ***[strcspn](https://linux.die.net/man/3/strcspn)** (3)* , ***[strdup](https://linux.die.net/man/3/strdup)** (3)* , ***[strfry](https://linux.die.net/man/3/strfry)** (3)* , ***[strlen](https://linux.die.net/man/3/strlen)** (3)* , ***[strncasecmp](https://linux.die.net/man/3/strncasecmp)** (3)* , ***[strncat](https://linux.die.net/man/3/strncat)** (3)* , ***[strncmp](https://linux.die.net/man/3/strncmp)** (3)* , ***[strncpy](https://linux.die.net/man/3/strncpy)** (3)* , ***[strpbrk](https://linux.die.net/man/3/strpbrk)** (3)* , ***[strrchr](https://linux.die.net/man/3/strrchr)** (3)* , ***[strsep](https://linux.die.net/man/3/strsep)** (3)* , ***[strspn](https://linux.die.net/man/3/strspn)** (3)* , ***[strstr](https://linux.die.net/man/3/strstr)** (3)* , ***[strtok](https://linux.die.net/man/3/strtok)** (3)* , ***[strxfrm](https://linux.die.net/man/3/strxfrm)** (3)*

## Referenced By

**[ibm_hosts](https://linux.die.net/man/1/ibm_hosts)** (1), **[strndup](https://linux.die.net/man/3/strndup)** (3), **[strtok_r](https://linux.die.net/man/3/strtok_r)** (3)