---
title: "sqlite(1): CLI for SQLite - Linux man page"
source: "https://linux.die.net/man/1/sqlite"
---

# sqlite(1) - Linux man page

## Name

sqlite - A command line interface for SQLite

## Synopsis

**sqlite** [ *options* ] *filename* [ *SQL* ]

**SUMMARY**

sqlite is a terminal-based front-end to the SQLite library. It enables you to type in queries interactively, issue them to SQLite and see the results. Alternatively, you can specify SQL code on the command-line. In addition it provides a number of meta-commands.

## Description

This manual page documents briefly the **sqlite** command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.

**GETTING STARTED**

To start the sqlite program, just type "sqlite" followed by the name the file that holds the SQLite database. If the file does not exist, a new one is created automatically. The sqlite program will then prompt you to enter SQL. Type in SQL statements (terminated by a semicolon), press "Enter" and the SQL will be executed.

For example, to create a new SQLite database named "ex1" with a single table named "tbl1", you might do this:

```
$ sqlite ex1
SQLite version 2.0.0
Enter ".help" for instructions
sqlite> create table tbl1(one  varchar (10), two smallint);
sqlite> insert into tbl1 values('hello!',10);
sqlite> insert into tbl1 values('goodbye', 20);
sqlite> select * from tbl1;
hello!|10
goodbye|20
sqlite>
```

**SQLITE META-COMMANDS**

Most of the time, sqlite just reads lines of input and passes them on to the SQLite library for execution. But if an input line begins with a dot ("."), then that line is intercepted and interpreted by the sqlite program itself. These "dot commands" are typically used to change the output format of queries, or to execute certain prepackaged query statements.

For a listing of the available dot commands, you can enter ".help" at any time. For example:

```
sqlite> .help
.dump ?TABLE? ...      Dump the database in an text format
.echo ON|OFF           Turn command echo on or off
.exit                  Exit this program
.explain ON|OFF        Turn output mode suitable for EXPLAIN on or off.
                       "off" will revert to the output mode that was
                       previously in effect
. header (s) ON|OFF      Turn display of headers on or off
.help                  Show this message
.indices TABLE         Show names of all indices on TABLE
.mode MODE             Set mode to one of " line (s)", " column (s)",
                       "insert", "list", or "html"
.mode insert TABLE     Generate SQL insert statements for TABLE
.nullvalue STRING      Print STRING instead of nothing for NULL data
.output FILENAME       Send output to FILENAME
.output stdout         Send output to the screen
.prompt MAIN CONTINUE  Replace the standard prompts
                       "sqlite > " and "   ...> "
                       with the strings MAIN and CONTINUE
                       CONTINUE is optional.
.quit                  Exit this program
.read FILENAME         Execute SQL in FILENAME
.reindex ?TABLE?       Rebuild indices
.schema ?TABLE?        Show the CREATE statements
.separator STRING      Change separator string for "list" mode
.show                  Show the current values for the following:
                       .echo
                       .explain
                       .mode
                       .nullvalue
                       .output
                       .separator
                       .width
.tables ?PATTERN?      List names of tables matching a pattern
.timeout MS            Try opening locked tables for MS milliseconds
.width NUM NUM ...     Set column widths for "column" mode
sqlite>
```

## Options

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUFJ22SHfHk1ds_c3_iBRjCsE8bdl8wx9zQWwF1V1xzwgy_q3UIWDLA77ePWhC9iK3h93MTVB0Koo1B7JqMyGIE5T1CD30tbcBGhQNbuHvC3BbweSO1ndWHoLcv56oElzD0Eym-rAxA4vytrOkMvoRPJSuhBMK6B-DXl0lh3Rmp7V9XEnSvDwFD-rdtbQ-W2HhmLG68igsRPmnv-V7lzyA4G5EBYpZHDFW07yuGfkUkAdptR99VEHo3MMYwacYeNrEP6DoxMYtXR58eLMl4_OpOhTIYfjL9eWjoPduIFuFTArLQteQCPHe1SOcBUqTL8TbtbBjuGk-6cQ_T26abe8GF5MUTkDheaB1fvCk2OPnziAXlCy4UzMe1FHxJvDJG0b-H6h9iJ-EdGkv_q5JbSptka8KFi9JIhLHvH8PO5PWqqc06XCKbuBYeAZSU8ljGiMlLGWsu7ez22Y-dzYMSzp-wZ5kao3l161WCLonYbfaR_0u5O0kJeI0GYZuLmgPOHRXw8Rr4TO8eZlJV0tH0tLEyoL_HbpO73wt6Q2kpyoq3bCwqygcgg4Ex8Ynjl6k-E_XfhXr9EPvscO8Bee1e0QuxpgUXYg52IeqS01d4Fl6r0PSndeBQg32TY4WQGOfE-NsrOQb6N41RkONwCVv8G0mIPe0xpw9Y0pf3oBUyHwOGZeNJrph-ceS7F02-lTBS33QEaFYPE4p1G27GH3dgwC7hsVRE1ivClTTUNeiPjpxmLkYnjhM3x7J8wEWsMw6hmD8Jb-wiRbcXeChJdjH8iqZhkh_u_M8_bJmnbCmY7E4WXxHt7jNbXU1evbme8A4B2K8WtSX4mas3XkaLQVAGlCbrfYYwdAh69vEoz0MBA4L-alKl3brmzT741_dD1NZagRCs5N6CDxNSsaG6L4WkU9bqDH0ZHEprAoNRDQUfWZKXC4z18qUgp9f5euzvOMXBx9TVwhPNYofYkFZOfZT0GzzvdkoB8FGu9ciU49pD7Uarsm_zRYJoBO5L_p13Y3qq-rD4Rx5RzcUCl2Z6ewDL8caMFDIy4lKohCa5uTUwkBIPMMKAhXfSsKdDqQR3RwKTKx6Qdhx3K8889A1SwilN8NyfXXsZxERewDm5YB7somEaDMnv_4vQh2aCjYhJn8qqCesq5N6IXA0Qh4FabIujl7b8okMO4iiPmffLVTpMyzZlMcRFd28DOYe516vE2sMqTJSb2ERZOjO6U0dX1DChIHMQDjkuSLCJL3dgVvZ1sSO8MsqKbE6yujXHpPUVBPkTuazxYhaGfZymoOEnmJ92DFqnTWiH5ozfGSxyqW0goXJj4WONCWkseVGJdmnnShF8hLHSsUHWGMaHNU4JFNSRqho9pGerXv5aKrsSfjay5Vf7pX_OLtRZby9HVUVrGugd_Xb-lJqihTH7AKOoKq5hD5ea04JZT69SM3ZtsCxt3h7KVCcfTCNwkPVRHR0lwK-e_h5nGl3bEejYDokmnFZOrEeV5UVUrPlH6FqxZ56f2vseX93dTIMhylMoX53h4R5YATIBLA69L42xaH9A-zRmg7ZxZmbfDpEfoiMqzmQhk5yEBTZFvBVEu-Tg1xMJ_jnzjO91IdO092ck1U-frZq9hxF5487f2QjzngI2_Pd7PMKlrmJ1L8fI-0cK92Yg7snGoCTIsmBsB6a1BnhvmllTiTwzSjr5hfUanfczngAq03TC2umTzRW-HlF5mlMdI4E0ffsp00PM5QO7Kop888K_Z1eLHdgqZG3NNWcZIqFfh3Z3IaNGFd7xuUbksiMwnZNUlmNAxNoXkU9OJnKirp6LmTyOJwJMffZkrz5Gm-OuUoMYq71yImFL_v_SdW9lmSlggVF_vSmduyzrWDC3htzZBfRlkhKVmLDRAbXS_jh9GLf5Vc_cuS_O80yz0PrUpWsEieZHa4oKdZQKhMeeSebAADLvTmBMdMy6uudAUoTIwwuf7LPEgr86NE47uZF0PJnsu_aUZMXGhDXfrIlEQGCnnqMjqsMbW186K8Vljcr3FUTRHCLXig40mOT3TwQr6hsLqzlUYeslx2QkL1IhT3AT0mOoe8ET8kpOrconwDZLjuM9RNBrcOvD8_kZCJcH7ayW-6bnEtd5y6JRnFnyqvP8dsZINJsLE-nphM0sxCZQ3t2r4Zl6hrY05sxkALbcpXdgENm_Sj2rMs0SkQwmsP7vvi5zjDUi1pUra2h8cswXqir1sn1fnTFHesE_VVDD6Z_Jq8GwGqLkJ6fzq4Gl1wdgPlpthM-8YnERydWR_64uCDkhZDMp_bltg3TM9XBQa60sf14wMlh_jo6oJPiGqn21F0k--vWDEuvNasylZQYxXQINXeaKVktmL745GKmKfQs7VNtbnN4Q8KsxGWNOlGBZ4ZWRwyoueaiAWAKtYU_QbVMQMxynFquvhP2DpcDhHsulbc7lwFfGqg8IHxkEYuCuST6Dc-ha99Q2jBT3W4sbz_H2NtR_HGtgAXaQ&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSINKQ44ejr35naO4x_dzS1JdCjhx8UJ6ebmPvF9ukilnRkVc2lW4FtP9OhtZhvKv6WIfeq53XFN-b6-NUr7Ak319Bn1w)

The program has the following options:

**-init file**
: Read in and process 'file', which contains "dot commands". You can use this file to initialize display settings.

**-html**

Set output mode to HTML.

**-list**

Set output mode to 'list'.

**-line**

Set output mode to 'line'.
**-column**
: Set output mode to 'column'.

**-separator** *separator*
: Specify which output field separator for 'list' mode to use. Default is '|'.

**-nullvalue** *string*
: When a null is encountered, print 'string'. Default is no string.

**-[no]header**
: Turn headers on or off. Default is off.

**-echo**

Print commands before execution.

## Output Mode

The SQLite program has different output modes, which define the way the output (from queries) is formatted.

In 'list' mode, which is the default, one record per line is output, each field separated by the separator specified with the **-separator** option or **.separator** command.

In 'line' mode, each column is output on its own line, records are separated by blank lines.

In HTML mode, an XHTML table is generated.

In 'column' mode, one record per line is output, aligned neatly in colums.

## Init File

sqlite can be initialized using resource files. These can be combined with command line arguments to set up sqlite exactly the way you want it. Initialization proceeds as follows:

o The defaults of

```
mode            = LIST
separator       = "|"
main prompt     = "sqlite> "
continue prompt = "   ...> "
```

are established.

o If a file .sqliterc can be found in the user's home directory, it is read and processed. It should only contain "dot commands". If the file is not found or cannot be read, processing continues without notification.

o If a file is specified on the command line with the -init option, it is processed in the same manner as .sqliterc

o All other command line options are processed

o The database is opened and you are now ready to begin.

## See Also

[http://www.hwaci.com/sw/sqlite/](http://www.hwaci.com/sw/sqlite/)  
The sqlite-doc package

## Author

This manual page was originally written by Andreas Rottmann <[rotty@debian.org](mailto:rotty@debian.org)>, for the Debian GNU/Linux system (but may be used by others).

## Referenced By

**[csync2](https://linux.die.net/man/1/csync2)** (1)