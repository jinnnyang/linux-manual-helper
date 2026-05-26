---
title: cap_to_name(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/cap_to_name"
---

# cap_to_name(3) - Linux man page

## Name

cap_from_text, cap_to_text, cap_to_name, cap_from_name - capability state textual representation translation

## Synopsis

**#include <sys/capability.h>**

**cap_t cap_from_text(const char *** *buf_p* **);**

**char *cap_to_text(cap_t** *caps* **, ssize_t *** *length_p* **);**

**int cap_from_name(const char *** *name* **, cap_value_t *** *cap_p* **);**

**char *cap_to_name(cap_value_t** *cap* **);**

Link with *-lcap* .

## Description

These functions translate a capability state between an internal representation and a textual one. The internal representation is managed by the capability functions in working storage. The textual representation is a structured, human-readable string suitable for display.

**cap_from_text** () allocates and initializes a capability state in working storage. It then sets the contents of this newly created capability state to the state represented by a human-readable, nul-terminated character string pointed to by *buf_p* . It returns a pointer to the newly created capability state. When the capability state in working storage is no longer required, the caller should free any releasable memory by calling **cap_free** () with *cap_t* as an argument. The function returns an error if it cannot parse the contents of the string pointed to by *buf_p* or does not recognize any *capability_name* or flag character as valid. The function also returns an error if any flag is both set and cleared within a single clause.

**cap_to_text** () converts the capability state in working storage identified by *cap_p* into a nul-terminated human-readable string. This function allocates any memory necessary to contain the string, and returns a pointer to the string. If the pointer *len_p* is not NULL, the function shall also return the full length of the string (not including the nul terminator) in the location pointed to by *len_p* . The capability state in working storage, identified by *cap_p* , is completely represented in the character string. When the capability state in working storage is no longer required, the caller should free any releasable memory by calling **cap_free** () with the returned string pointer as an argument.

**cap_from_name** () converts a text representation of a capability, such as "cap_chown", to its numerical representation ( **CAP_CHOWN=0** ), writing the decoded value into **cap_p* . If *cap_p* is NULL no result is written, but the return code of the function indicates whether or not the specified capability can be represented by the library.

**cap_to_name** () converts a capability index value, *cap* , to a libcap-allocated textual string. This string should be deallocated with **cap_free** ().

## Textual Representation

A textual representation of capability sets consists of one or more whitespace-separated *clauses* . Each clause specifies some operations on a capability set; the set starts out with all capabilities lowered, and the meaning of the string is the state of the capability set after all the clauses have been applied in order.

Each clause consists of a list of comma-separated capability names (or the word ' **all** '), followed by an *action-list* . An action-list consists of a sequence of *operator flag* pairs. Legal operators are: ' **=** ', ' **+** ', and ' **-** '. Legal flags are: ' **e** ', ' **i** ', and ' **p** '. These flags are case-sensitive and specify the Effective, Inheritable and Permitted sets respectively.

In the capability name lists, all names are case-insensitive. The special name ' **all** ' specifies all capabilities; it is equivalent to a list naming every capability individually.

Unnamed capabilities can also be specified by number. This feature ensures that libcap can support capabilities that were not allocated at the time libcap was compiled. However, generally upgrading libcap will add names for recently allocated capabilities.

The ' **=** ' operator indicates that the listed capabilities are first reset in all three capability sets. The subsequent flags (which are optional when associated with this operator) indicate that the listed capabilities for the corresponding set are to be raised. For example: "all=p" means lower every capability in the Effective and Inheritable sets but raise all of the Permitted capabilities; or, "cap_fowner=ep" means raise the Effective and Permitted override-file-ownership capability, while lowering this Inheritable capability.

In the case that the leading operator is ' **=** ', and no list of capabilities is provided, the action-list is assumed to refer to 'all' capabilities. For example, the following three clauses are equivalent to each other (and indicate a completely empty capability set): "all="; "="; "cap_chown,<every-other-capability>=".

The operators, '+' and '-' both require an explicit preceding capability list and one or more explicit trailing flags. The '+' operator will raise all of the listed capabilities in the flagged capability sets. The '-' operator will lower all of the listed capabilities in the flagged capability sets. For example: "all+p" will raise all of the Permitted capabilities; "cap_fowner+p-i" will raise the override-file-ownership capability in the Permitted capability set and lower this Inheritable capability; "cap_fowner+pe-i" and "cap_fowner=+pe" are equivalent.

## Return Value

**cap_from_text** (), **cap_to_text** () and **cap_to_text** () return a non-NULL value on success, and NULL on failure. **cap_from_text** () returns 0 for success, and -1 on failure (unknown capability).

On failure, *errno* is set to **EINVAL** , or **ENOMEM** .

## Conforming To

**cap_from_text** () and **cap_to_text** () are specified by the withdrawn POSIX.1e draft specification. **cap_from_name** () and **cap_to_name** () are Linux extensions.

## Example

The example program below demonstrates the use of **cap_from_text** () and **cap_to_text** (). The following shell session shows a some example runs:

: 
  ```
  $ ./a.out "cap_chown=p cap_chown+e"
  caps_to_text() returned "= cap_chown+ep"
  $ ./a.out "all=pe cap_chown-e cap_kill-pe"
  caps_to_text() returned "=ep cap_chown-e cap_kill-ep"
  ```

The source code of the program is as follows:

```
#include <stdlib.h>
#include <stdio.h>
#include <sys/capability.h>

#define handle_error(msg) \
    do { perror(msg); exit(EXIT_FAILURE); } while (0)

int
main(int argc, char *argv[])
{
    cap_t caps;
    char *txt_caps;

   if (argc != 2) {
        fprintf(stderr, "%s <textual-cap-set>\n", argv[0]);
        exit(EXIT_FAILURE);
    }

   caps = cap_from_text(argv[1]);
    if (caps == NULL)
        handle_error("cap_from_text");

   txt_caps = cap_to_text(caps, NULL);
    if (txt_caps == NULL)
        handle_error("cap_to_text");

   printf("caps_to_text() returned \"%s\"\n", txt_caps);

   if (cap_free(txt_caps) != 0 || cap_free(caps) != 0)
        handle_error("cap_free");

   exit(EXIT_SUCCESS);
}
```

## See Also

**[libcap](https://linux.die.net/man/3/libcap)** (3), **[cap_clear](https://linux.die.net/man/3/cap_clear)** (3), **[cap_compare](https://linux.die.net/man/3/cap_compare)** (3), **[cap_copy_ext](https://linux.die.net/man/3/cap_copy_ext)** (3), **[cap_get_file](https://linux.die.net/man/3/cap_get_file)** (3), **[cap_get_proc](https://linux.die.net/man/3/cap_get_proc)** (3), **[cap_init](https://linux.die.net/man/3/cap_init)** (3), **[capabilities](https://linux.die.net/man/7/capabilities)** (7)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEMFnWH0SumHeiT_AiJlGz_8&pixel=true) ![https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRI1Ic6jC4Umro5n1h4QbtBOOYUozaAlhKgCfrqO5yRgEIxHmJpkkIyEZ_pE-9aTTmLwHqD3ngRFJcU_KC7h1hhLbB7Xw)