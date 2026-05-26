---
title: "pcre_compile(3): Perl-compatible regex - Linux man page"
source: "https://linux.die.net/man/3/pcre_compile"
---

# pcre_compile(3) - Linux man page

## Name

PCRE - Perl-compatible regular expressions

## Synopsis

**#include <pcre.h>**

**pcre *pcre_compile(const char *** *pattern* **, int** *options* **,**

: **const char **** *errptr* **, int *** *erroffset* **, const unsigned char *** *tableptr* **);**

## Description

This function compiles a regular expression into an internal form. It is the same as **pcre_compile2()** , except for the absence of the *errorcodeptr* argument. Its arguments are:

*pattern* A zero-terminated string containing the regular expression to be compiled *options* Zero or more option bits *errptr* Where to put an error message *erroffset* Offset in pattern where error was found *tableptr* Pointer to character tables, or NULL to use the built-in default

The option bits are:

PCRE_ANCHORED Force pattern anchoring PCRE_AUTO_CALLOUT Compile automatic callouts PCRE_BSR_ANYCRLF \R matches only CR, LF, or CRLF PCRE_BSR_UNICODE \R matches all Unicode line endings PCRE_CASELESS Do caseless matching PCRE_DOLLAR_ENDONLY $ not to match newline at end PCRE_DOTALL . matches anything including NL PCRE_DUPNAMES Allow duplicate names for subpatterns PCRE_EXTENDED Ignore white space and # comments PCRE_EXTRA PCRE extra features (not much use currently) PCRE_FIRSTLINE Force matching to be before newline PCRE_JAVASCRIPT_COMPAT JavaScript compatibility PCRE_MULTILINE ^ and $ match newlines within data PCRE_NEWLINE_ANY Recognize any Unicode newline sequence PCRE_NEWLINE_ANYCRLF Recognize CR, LF, and CRLF as newline sequences PCRE_NEWLINE_CR Set CR as the newline sequence PCRE_NEWLINE_CRLF Set CRLF as the newline sequence PCRE_NEWLINE_LF Set LF as the newline sequence PCRE_NO_AUTO_CAPTURE Disable numbered capturing paren- theses (named ones available) PCRE_UNGREEDY Invert greediness of quantifiers PCRE_UTF8 Run in UTF-8 mode PCRE_NO_UTF8_CHECK Do not check the pattern for UTF-8 validity (only relevant if PCRE_UTF8 is set)

PCRE must be built with UTF-8 support in order to use PCRE_UTF8 and PCRE_NO_UTF8_CHECK.

The yield of the function is a pointer to a private data structure that contains the compiled pattern, or NULL if an error was detected. Note that compiling regular expressions with one version of PCRE for use with a different version is not guaranteed to work and may cause crashes.

There is a complete description of the PCRE native API in the **pcreapi** page and a description of the POSIX API in the **pcreposix** page.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWulmXr-jyxQQwYfINGosbiO2kUuqdny6lLVRZte-qme-vAXDZQO3EBMrAve-srSIT4TnIO9RnXfUu-CSHMpzcCdEJSsldbQQn_pBoYJN3H_RTYpOd96XaKmva0mDawnkk2FMI5VO3DREM8_-o5MqpPdJGrVAm4IF79D5dHaJZ-ivSRc_fbqb5-1iRuGEMF3HNVl56fbuYSwG2jm6DR6D9p06qMGRtj0ZzR1iuHHlCZMnLrQrFzVtx9_exgCKZq57qwKWEBUlVsuH5I5iroLnyeTwm8Qwr3LhPB3pzUvsL-6qyTPYOaMK6VdJCsmk-Oc0hPkq5KfWelgJQO271Mj1LLXll6WSsiFjRiwY6Cr22HEiQQ0IoMUYTQS292fhA7DfJ8ze7VVsAVr_-OyT6Bq62u6MyefMCl0lWf_JVPv9QGyHsDmegZNMosABIuluqsQMXqzb0DdoVBIT54GDzHLixfRSlfdg729_tKXjSze9ZM9XSYYhAc791Q0RNYaJKwha46iR1cMangqwBfcoBWK0gqFv0VBqHe-sbVh2VBBZDRa8dbaf4NOLk-W-B_b6_ydEI_XlrL9EnNv1rWu-ZZrjJrudarogtQ-MhL-sSyAr1uX36dZtRzvC_5-rtCoQRm5WzOwL0YBDMKij16yzTcX-K_gl1q3QtfDxcJyKkEaIMTJryMNE0juVfKGt2dcEe5ENQ5Y-UjlffGrYOBrarqw6T8LGIWlVY8TpNuGmqTSl5B2Jn1xPkraUhpb7Ql8LpGkRrmUmslMo-CESDldwjl6M6Cm6fpXs4K9IghHuRJoNeiQFylvgDUsmPynD5WEfYoGJmm-b6qDj_trfpeI3tr03DoDbq5x2yQJ156oX_pzaigqpZcp2ZknrtlZsKPQotVQhpjUhE_o8rhw40DcfCsKIKBm81vFuDASzcJfJcwUZ0kB9JzX3H-kGp5VKRKUPvA2AnL-8TQS-cF8vwMeAlQR_vV6NqWYY4tAPVPlHgXleGkApUvbaJ4Lglzh03gwOa5F8GowotLqOV38yIzFteYrsSDOeq8WdPBNblGvnKqymrzykGjQYZF06xOUtsLc7JI7FHvZ6G6lxIbKQ2w0EcGZjcYLU20sRo6yoTrl13vguVhwQ7QaU7-ZW67b7ahw5GrxpgLhRVSPKsez8e7RLFhSqgwCbQ28zibeMFfpl7CrGMNGw5HuntpeVNRmhY8yHMXnE5i0VIBuciBD-1l8SGKGeg-N7qv2CexUOW4JYi06a6wb23EHWOeBrlzCr_jOyk3_o3Ze_b3U6kDzLdQ1lnztaIqwAXIkB8f-ZfZ0jhDjMT8KK7VBSYZFSozChvcXoUmwOnZKCH19H-8lJsxr0SzwQ6_FL-P387JNEUcHPA99HfQlI2zALwjQt_FYmn3ckicLac00RGQQcP64qp_1jyqSuRDKm2UujrBqkPPcrHGg4XjYP8L3mZFBUA7iU75RSlHUo5Z3bt6P1A34-U49BakJK2YrlbeqAxJyRf76LK2FQCjYRBj7swHjNx25f2QWGWCGhcG0kPhWwwdpYmSXJCv1oreYl85Wsm1JcItjb9ANFeBSJE810DKnXePB55xUzPg5HQRp6MdTDCIQqAqYHHAgh7_AO6Tr_RUSt4FR93gYJZBXuEVfQNzgGtQEVzoNXazzTJBIXagVIPN8tsXuUjAiqoYrRLWA_x2o2P5DEex9CqC5Iev_DMTvpssgQgfa9kmNbk58-NvpLU6k9OfUFHF3UAA_zdx65emkjz9kBzGFpBqfwYoohwNycF2UBHz8R5cZwWk4lZnzMryKz662GFwb2VJGSQzy_5dnb5QyvQqU29pwori4sa9gtK40MMDnUSNttTb_LuL-9nXE0XIdqA4FOaN7BMtkqfoXnxGUPZX984wJqmPo4T6ABOBBVeOtGFIAR7OFBFr1eLS-cw_At6gR4UegNPrSrRt4UiB78mjbxHGkvsV-cUmO_w_RFMhlhDgI4R8r6x9lqw2jDw4jkUaD5ytFCw2RJ2PHFaS8UUN95Eau5Bqs-flingpoGpMMOm0qiaqttkvx9XYRn4RsWiT4utce44b2V_CBElGD08TUdnJ4EghnNazYuvYWrR99_490d99ljdgj7_JVgUX5YE5wXppT1Da9qUW6VjBLwXOrpfrjbjYzi-DcYyc_z57ZvETzKw8aPSmtwOSKD7Dz3YMOEp_8MlV90JJ-KdbRhEodPKurpNzrmvESyJ5QcXxsEhYgmRa2KohHSL_xGM-teOwdbPDIa3o8kmInoTm1WKIOR0nVnkCp2b0HyonqsFEp_ZWQTTaBxwsOkCcxRDeRy9n3kKN7rCvroB2-45cSpxZ_ZgeQ7yhwRqtsSvCiADJFNQv4soFf8WYpKT4fLLsvf5Rca-BI8OzgVy11SJ5X8Oj88P2MHVZ8swB7AYVO40z03rZA8XLMOpwtSz0oTapA7alAFJbVMsaaKOTEEvhPcU6E9wtrlDbfhSfiyfhfERU5rmtaN2PwUJB6nUEUzwuHdE&opi=122715837)Learn moreReplayLearn more