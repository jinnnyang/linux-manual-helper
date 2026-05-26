---
title: htdig(1) - Linux man page
source: "https://linux.die.net/man/1/htdig"
---

# htdig(1) - Linux man page

## Name

htdig - retrieve HTML documents for ht://Dig search engine

## Synopsis

**htdig** *[options]*

## Description

Htdig retrieves HTML documents using the HTTP protocol and gathers information from these documents which can later be used to search these documents. This program can be referred to as the search robot.

## Options

**-**
: Get the list of URLs to start indexing from standard input. This will override the default parameter *start_url* specified in the config file and the file supplied to the *-m* option.

**-a**
: Use alternate work files. Tells htdig to append *.work* to database files, causing a second copy of the database to be built. This allows the original files to be used by htsearch during the indexing run.

**-c *configfile***
: Use the specified *configfile* instead of the default.

**-h *maxhops***
: Restrict the dig to documents that are at most *maxhops* links away from the starting document. This only works if option *-i* is also given.

**-i**
: Initial. Do not use any old databases. Old databases will be erased before runing the program.

**-m *filename***
: Minimal run. Only index the URLs given in the file *filename* , ignoring all others. URLs in the file should be formatted one URL per line. **-s** Print statistics about the dig after completion.

**-t**
: 
  Create an ASCII version of the document database. This database is easy to parse with other programs so that information can be extracted from it for purposes other than searching. One could gather some interesting statistics from this database.
  
  |               |                                                          |
  |---------------|----------------------------------------------------------|
  | **Fieldname** | **Value**                                                |
  | u             | URL                                                      |
  | t             | Title                                                    |
  | a             | State                                                    |
  |               | (0 normal, 1 not found, 2 not indexed, 3 obsolete)       |
  | m             | Time of last modification reported by the server         |
  | s             | Document Size in bytes                                   |
  | H             | Excerpt of the document                                  |
  | h             | Meta Description                                         |
  | l             | Time of last rerievial                                   |
  | L             | Count of links in the document or of *outgoing links*    |
  | b             | Number of links to the document, also called             |
  |               | *incoming* links or *backlinks*                          |
  | c             | Hop count of this document                               |
  | g             | Signature of this document                               |
  |               | (used to detect duplicates)                              |
  | e             | E-Mail address to use for a notification from *htnotify* |
  | n             | Date on which such notification is sent                  |
  | S             | Subject of the notfication message                       |
  | d             | The text of Incoming links pointing to this document     |
  |               | (e.g. <a href="docURL">description</a>)                  |
  | A             | Anchors in the document (i.e. <A NAME=...)               |

**-u *username:password***
: Tells htdig to send the supplied username and password with each HTTP request. The credentials will be encoded using the *'Basic'* authentication method. There **HAS** to be a colon (:) between the username and password.

**-v**
: Verbose mode. This increases the verbosity of the program. Using more than 2 is probably only useful for debugging purposes. The default verbose mode (using only one -v) gives a nice progress report while digging. Please consult the section below on the exact format of the progress report.

## Format of the Progress Report Given in Verbose Mode

A line is shown for each URL, with 3 numbers before the URL and some symbols after the URL. The first number is the number of documents parsed so far, the second is the DocID for this document, and the third is the hop count of the document (number of hops from one of the start_url documents). Signification of the sybols printed after the url:

*"*"* is printed for a link already visited
*"+"* is printed for a new link just queued
*"-"* is output for a link rejected for any of a number of reasons. To find out what those reasons are, you need to run htdig with at least 3 *-v* options, i.e. *-vvv* .
If there are no "*", "+" or "-" symbols after the URL, it doesn't mean the document was not parsed or was empty, but only that no links to other documents were found within it. With more verbose output, these symbols will get interspersed in several lines of debugging output.

## Files

**/etc/htdig/htdig.conf**
: The default configuration file. **/var/lib/htdig/db.docdb** Stores data about each document (title, url, etc.). **/var/lib/htdig/db.words.db, /var/lib/htdig/db.words.db_weakcmpr** Record which documents each word occurs in. **/var/lib/htdig/db.excerpts** Stores start of each document to show context of matches.

## See Also

Please refer to the HTML pages (in the htdig-doc package) **/usr/share/doc/htdig-doc/html/index.html** and the manual pages ***[htdigconfig](https://linux.die.net/man/8/htdigconfig)** (8)* , ***[htmerge](https://linux.die.net/man/1/htmerge)** (1)* , ***[htnotify](https://linux.die.net/man/1/htnotify)** (1)* , ***[htsearch](https://linux.die.net/man/1/htsearch)** (1)* and ***[rundig](https://linux.die.net/man/1/rundig)** (1)* for a detailed description of ht://Dig and its commands.

## Author

This manual page was written by Christian Schwarz, modified by Stijn de Bekker. It is updated and maintained by Robert Ribnitz and based on the HTML documentation of ht://Dig.

## Referenced By

**[htdig-pdfparser](https://linux.die.net/man/1/htdig-pdfparser)** (1), **[htdump](https://linux.die.net/man/1/htdump)** (1), **[htload](https://linux.die.net/man/1/htload)** (1), **[htpurge](https://linux.die.net/man/1/htpurge)** (1), **[htstat](https://linux.die.net/man/1/htstat)** (1) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWppq1mzNftqk2LcWOgEI9xlk80z25QRqHpXhEQTfud6vlzK8yrHVw3mEKvtk7Je0pYVgDXWPHekYgwcjK9koTf1eDQRss6U2jfp8EP-VVPaHQOueoOfB_K7WO55fsXJdWom3OqsDEqccH2vKROFMoxFGyXMd7bnKT9VbpIo86uSyKEKAMS1MgtBlP8GjTS1SNgrpQnAaiBrbpTuwWBe0f4O-WcrFu1qpjYu35ZwC95Zexgla-BrdLa_9SACTo70MvVCpfqLtIka4BFj1FDsSk2SnGj4bY9bt58bCqMua1Jf7V1X94UWH6xy52clRcio_A0R4DXtvISlvitmepVoQzz5eI0bDEosdyWqqr2-XdCfBVBsuKepYzlojSVQvDr7pxg8iGr_dyo8GCUqBQZKXSzwg1FMuhCBxdsuuGNQY6FBWH1ZfRy0L5DzA1HUNvxGtv6FUS5jvJ6kgLXtazvh0wPwe-Fl9eqYr2SRAXtpwlNKdGtwuNHgZ2GoXAKVLKbVAR_MANaI00KkAm7HwcATvV43z1PVBIF_Sg6ReTkPw6SncoV3EDRY52ngTaSWsx9NRCNKe49FCLg2XGx1lA9ZG1la33ek4fseuJdeEgvDC6ifDcUhy_j2VHJURJSu81MCA0XaeKBI3uSgzd-5UjobioKHcvImtMYdaG_cB14rDCOw-IjcYaPczLaYD6ZCDAR_aj9Mb-oDijlBsiQ3QbDJYuTmSblj-NCp7-twBMSDRIhUk5SibTqjH2fh3KNcxqbbBMIIoHObw8L5vv5d_CbYUIk6YZ46Ounm7xhCZkhuMZ-cLzUIEOJrY8f_N_OwU2JH55uc0ibCWJscT0HuKLZM4UQfMI44roMIOvN1QVDY7dV7SvpDFWSRt9_sNzaNUj3KLZWsTk67dCG-E4PefxFz0nd6zmzF90PB3twH2cb124MgdBDUUK77ZrE10fZETAfJW0DiEnrpbWH41j1Q_a5yS8IVsicnrcGsN7XQTcDT0pXyQ3uCk968q8l7fs35BFvvkTSPR8olRrF93qS1qDB0iccVbna_JQ9tT6PjmBW2h0-ogSAmaP9gJtjdi6hrraJl6gGeqNwQjMbOuu0NHSHbWNI73DsiNuZRIsiheDJY21AtUPOroquca5o7f2x-hFymXxX9ryvEYEPzINR19wGIk-WlJqPKOpZX2dZhclvsWnaDWNBtBjzn-w7nBpCqViEOsBrqkJxGxI6TlsaKcDCw6SMDybD5RWBID6N7q2G7Xio3aQbrl9B5ixJljUuBTiiVuRz1PiDYi-WmiOEseW4k-odXFWmJoUrx7B3QrCweLEunh3XnrEN3ovsLK_lSaUV6CC3M_pzppZroDz-OO49Jg9YQUdRj1I7r1W3GxA7EiJMfG0nqIZFRE4NARZH1rowzBY0AFOQWU6pnUXscTHsV1VR7zCU3aAnw0f02qBBfx8ErYjRFFFzcqGCBxH25nqsH8H4ANr-EVcr1_7Me0n-psmzkj3wwBe_Og_y93ebxn6jumhqCuYWuz0-1n9prH0lkfzvgdN2YjkrQWnkO0OEeXLlCgtWxqjU1umB6naDTKP-5rIVwY7nWuIY9kCr06YMLjA1xZDpckwL82cnpuoMlDQBvKwzrPtI8mriBy4emJG6bRnQNKpPev8fJ8C_ALsCyTodWSoGdd-gyT3SNcfuj_xkGamUMqej0O168fKbDPo2fZc5jeQ9iwtbY7bJStjwav8qyKBOF8LtWxXuPVleg3QSXVGr_Qh-kXAS4VozrHgG1Xa-YUpYtdzbcNFDnlLwAcSUaVuoq-oEK2AxldaDqQvygUHOAz1342lep6CEfBG9wMjuE204gog5ygv6FfNIElW_GtqDn1WueOozrj9wN9ulaXJGXMhImlztxxpVtephCkC-Tk74PYc-EH_lt3IAdt2Xl-vPqw9qkpBuLeHzB23RVlS7CcWsW01Dp2niSDmQwbdYiIGXdjFBA8PVzdZK_aRyylcmQH8yXiBhNTDCpwy67ssauCg39DAIeuvAit9BHmDPqpx2QYObAhIv8vl2NmA1-Xvyc7eHi9KypigJ8cuIXu1jNff4fcnMhc847x8qCuQ6bmndF2OvKsWOVDIx9mBqOoSjRIVJ26AtxdNiIMUS63MW3x5g41JY3qGRr0SJeS4Q8nGwrChWZ9Oeu45PCK0CTzOUMfFcpCEhMkwBXiNsbK4fGBaxtDA5x6QQE25rXZQKD-WxnRj7oVm4dShsQ-M4wnUHZ1vfO_QHOEi_ma1gsbd4nBCSYq6dIezJHT_q9D50mwh5rpS1QxWX-D0BFjAcZu4b5ZkXheXDiskNDKz0SZYqlI0PdN68rOagCT0oaa0kjEwjEWBsgecD2XogDDE5lb3UGnqZFRncyCMGmWWXhDA8pd5rRXuZhlkn3xq4cV0rz5Yub5ofk4g0JCU0QjTGcbtExWny4vOTtsVZSdLhEEpwJYnIv6IUsgl0SGdTNhyNXRdGBvsHnrpSlrupdAvd6Hn7e7w&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTqQq8XDbkRJCeErE_IDWw-Sj-Pmx_BGbA8l8HHZ3AQ35Uurfz5FdLdnFaWZUkDrV2PAaKmU35efM02O7OJAGWduDEteg)