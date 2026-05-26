---
title: "git-grep(1): Print lines matching pattern - Linux man page"
source: "https://linux.die.net/man/1/git-grep"
---

# git-grep(1) - Linux man page

## Name

git-grep - Print lines matching a pattern

## Synopsis

```
git grep  [-a | --text] [-I] [-i | --ignore-case] [-w | --word-regexp]
           [-v | --invert-match] [-h|-H] [--full-name]
           [-E | --extended-regexp] [-G | --basic-regexp]
           [-F | --fixed-strings] [-n]
           [-l | --files-with-matches] [-L | --files-without-match]
           [-z | --null]
           [-c | --count] [--all-match] [-q | --quiet]
           [--max-depth <depth>]
           [--color[=<when>] | --no-color]
           [-A <post-context>] [-B <pre-context>] [-C <context>]
           [-f <file>] [-e] <pattern>
           [--and|--or|--not|(|)|-e <pattern>...]
           [--cached | --no-index | <tree>...]
           [--] [<pathspec>...]
```

## Description

Look for specified patterns in the tracked files in the work tree, blobs registered in the index file, or blobs in given tree objects.

## Options

--cached

: Instead of searching tracked files in the working tree, search blobs registered in the index file.

--no-index
: Search files in the current directory, not just those tracked by git.

-a, --text
: Process binary files as if they were text.

-i, --ignore-case
: Ignore case differences between the patterns and the files.

-I
: Don't match the pattern in binary files.

--max-depth <depth>
: For each <pathspec> given on command line, descend at most <depth> levels of directories. A negative value means no limit.

-w, --word-regexp
: Match the pattern only at word boundary (either begin at the beginning of a line, or preceded by a non-word character; end at the end of a line or followed by a non-word character).

-v, --invert-match
: Select non-matching lines.

-h, -H
: By default, the command shows the filename for each match. -h option is used to suppress this output. -H is there for completeness and does not do anything except it overrides -h given earlier on the command line.

--full-name
: When run from a subdirectory, the command usually outputs paths relative to the current directory. This option forces paths to be output relative to the project top directory.

-E, --extended-regexp, -G, --basic-regexp
: Use POSIX extended/basic regexp for patterns. Default is to use basic regexp.

-F, --fixed-strings
: Use fixed strings for patterns (don't interpret pattern as a regex).

-n
: Prefix the line number to matching lines.

-l, --files-with-matches, --name-only, -L, --files-without-match
: Instead of showing every matched line, show only the names of files that contain (or do not contain) matches. For better compatibility with *git diff* , --name-only is a synonym for --files-with-matches.

-z, --null
: Output \0 instead of the character that normally follows a file name.

-c, --count
: Instead of showing every matched line, show the number of lines that match.

--color[=<when>]
: Show colored matches. The value must be always (the default), never, or auto.

--no-color
: Turn off match highlighting, even when the configuration file gives the default to color output. Same as --color=never.

-[ABC] <context>
: Show context trailing (A - after), or leading (B - before), or both (C - context) lines, and place a line containing -- between contiguous groups of matches.

-<num>
: A shortcut for specifying -C<num>.

-p, --show-function
: Show the preceding line that contains the function name of the match, unless the matching line is a function name itself. The name is determined in the same way as *git diff* works out patch hunk headers (see *Defining a custom hunk-header* in **[gitattributes](https://linux.die.net/man/5/gitattributes)** (5)).

-f <file>
: Read patterns from <file>, one per line.

-e
: The next parameter is the pattern. This option has to be used for patterns starting with - and should be used in scripts passing user input to grep. Multiple patterns are combined by *or* .

--and, --or, --not, ( ... )
: Specify how multiple patterns are combined using Boolean expressions. --or is the default operator. --and has higher precedence than --or. -e has to be used for all patterns.

--all-match
: When giving multiple pattern expressions combined with --or, this flag is specified to limit the match to files that have lines to match all of them.

-q, --quiet
: Do not output matched lines; instead, exit with status 0 when there is a match and with non-zero status when there isn't.

<tree>...
: Instead of searching tracked files in the working tree, search blobs in the given trees.

--
: Signals the end of options; the rest of the parameters are <pathspec> limiters.

<pathspec>...
: If given, limit the search to paths matching at least one pattern. Both leading paths match and **[glob](https://linux.die.net/man/7/glob)** (7) patterns are supported.

## Examples

git grep *time_t* - **.[ch]*

: Looks for time_t in all tracked .c and .h files in the working directory and its subdirectories.

git grep -e '#define\' --and \( -e MAX_PATH -e PATH_MAX \)
: Looks for a line that has #define and either MAX_PATH or PATH_MAX.

git grep --all-match -e NODE -e Unexpected
: Looks for a line that has NODE or Unexpected in files that have lines that match both.

## Author

Originally written by Linus Torvalds < **[torvalds@osdl.org](mailto:torvalds@osdl.org)** [1] >, later revamped by Junio C Hamano.

## Documentation

Documentation by Junio C Hamano and the git-list < **[git@vger.kernel.org](mailto:git@vger.kernel.org)** [2] >.

## Git

Part of the **[git](https://linux.die.net/man/1/git)** (1) suite

## Notes

1.

[torvalds@osdl.org](mailto:torvalds@osdl.org)
: [mailto:torvalds@osdl.org](mailto:torvalds@osdl.org)

2.

[git@vger.kernel.org](mailto:git@vger.kernel.org)
: [mailto:git@vger.kernel.org](mailto:git@vger.kernel.org)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[Now Withdraw Without Waiting](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CzDspGKgBauiUHLOIm9cPxqbFmQSSs-f6hgHo27LC7BWI1Yim1TIQASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTlAU_QRilMy5GrgkqqxAcQtqflbaHpxR-beByOgQX3mikmalqBhl6HiJR7zVdNxpYf_TBnOw2h0vlBzss_DJnb21yYWBUFfHjvr0W25v5Xr-pExZOhap9hpMM0CAEPBzlgLNgwIrB-SGXOmrEdfW9yOy-4atQul7c5popXOwtp8yAibueiPWv_IWR7OE0r7U8lJ9u9uSKXW2lZWvRp_kMeCu8u5xHcIrUSV2t5uHgjwXdXL50jtWapM7AySjrqEuUX5F9sLoSvVa6KYHb2jxF12XGTno-P_u3Sqcs_sCHGhaI-nQCehtDABNzfo4nVBYgFwqGDkleAB_a5kpUDqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlibjbm5_LCUA7EJVnQPPrnWOieACgGYCwHICwGqDQJKUMgNAeoNEwjNh725_LCUAxUzxOYEHUZTMUPwDQKIDgmwDsePgPMY2BML0BUByhYCCgD4FgGAFwGyFxAYASoKOTI0NjQ0NTY0NFAGuhcCOAGqGBcJAAAAAAAv0kASCjkyNDY0NDU2NDQYAbIYCRIC704YASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI6IC9ufywlAMVM8TmBB1GUzFDEAEYASAAEgLNJ_D_BwE&num=1&cid=CAQS0gEABaugfQIr8JQQxj62svAfyQ7K3fZKSMQpjeJlyfPdRxcxEgkXgJ0breTuh0p3nPED9j2LaFSGxNXlR7l4cuhBAiUVUAsj5csAqvhFZ3BzztISL0IDb0W7MxMtIreOvY6eiietKQB5gHZsINpCW_Nh6QZhijilsSAltboRZSziWpTgLf14v9ep3-tXRtRr-4kLsCMI5JIPJbOhQB2InFFKngifcVX2Yfrx4ddX-QAT45cC02M9F8oXJpamrK_hiQCdjI1MAmiJgDuA26zfPtXa76gYAQ&sig=AOD64_0KrB0ESvB9o1gkVnsBzmety6hgfg&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMI6IC9ufywlAMVM8TmBB1GUzFDEAEYASAAEgLNJ_D_BwE)[5 reasons why people like trading futures with us.](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CzDspGKgBauiUHLOIm9cPxqbFmQSSs-f6hgHo27LC7BWI1Yim1TIQASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTlAU_QRilMy5GrgkqqxAcQtqflbaHpxR-beByOgQX3mikmalqBhl6HiJR7zVdNxpYf_TBnOw2h0vlBzss_DJnb21yYWBUFfHjvr0W25v5Xr-pExZOhap9hpMM0CAEPBzlgLNgwIrB-SGXOmrEdfW9yOy-4atQul7c5popXOwtp8yAibueiPWv_IWR7OE0r7U8lJ9u9uSKXW2lZWvRp_kMeCu8u5xHcIrUSV2t5uHgjwXdXL50jtWapM7AySjrqEuUX5F9sLoSvVa6KYHb2jxF12XGTno-P_u3Sqcs_sCHGhaI-nQCehtDABNzfo4nVBYgFwqGDkleAB_a5kpUDqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlibjbm5_LCUA7EJVnQPPrnWOieACgGYCwHICwGqDQJKUMgNAeoNEwjNh725_LCUAxUzxOYEHUZTMUPwDQKIDgmwDsePgPMY2BML0BUByhYCCgD4FgGAFwGyFxAYASoKOTI0NjQ0NTY0NFAGuhcCOAGqGBcJAAAAAAAv0kASCjkyNDY0NDU2NDQYAbIYCRIC704YASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI6IC9ufywlAMVM8TmBB1GUzFDEAEYASAAEgLNJ_D_BwE&num=1&cid=CAQS0gEABaugfQIr8JQQxj62svAfyQ7K3fZKSMQpjeJlyfPdRxcxEgkXgJ0breTuh0p3nPED9j2LaFSGxNXlR7l4cuhBAiUVUAsj5csAqvhFZ3BzztISL0IDb0W7MxMtIreOvY6eiietKQB5gHZsINpCW_Nh6QZhijilsSAltboRZSziWpTgLf14v9ep3-tXRtRr-4kLsCMI5JIPJbOhQB2InFFKngifcVX2Yfrx4ddX-QAT45cC02M9F8oXJpamrK_hiQCdjI1MAmiJgDuA26zfPtXa76gYAQ&sig=AOD64_0KrB0ESvB9o1gkVnsBzmety6hgfg&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMI6IC9ufywlAMVM8TmBB1GUzFDEAEYASAAEgLNJ_D_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CzDspGKgBauiUHLOIm9cPxqbFmQSSs-f6hgHo27LC7BWI1Yim1TIQASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTlAU_QRilMy5GrgkqqxAcQtqflbaHpxR-beByOgQX3mikmalqBhl6HiJR7zVdNxpYf_TBnOw2h0vlBzss_DJnb21yYWBUFfHjvr0W25v5Xr-pExZOhap9hpMM0CAEPBzlgLNgwIrB-SGXOmrEdfW9yOy-4atQul7c5popXOwtp8yAibueiPWv_IWR7OE0r7U8lJ9u9uSKXW2lZWvRp_kMeCu8u5xHcIrUSV2t5uHgjwXdXL50jtWapM7AySjrqEuUX5F9sLoSvVa6KYHb2jxF12XGTno-P_u3Sqcs_sCHGhaI-nQCehtDABNzfo4nVBYgFwqGDkleAB_a5kpUDqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlibjbm5_LCUA7EJVnQPPrnWOieACgGYCwHICwGqDQJKUMgNAeoNEwjNh725_LCUAxUzxOYEHUZTMUPwDQKIDgmwDsePgPMY2BML0BUByhYCCgD4FgGAFwGyFxAYASoKOTI0NjQ0NTY0NFAGuhcCOAGqGBcJAAAAAAAv0kASCjkyNDY0NDU2NDQYAbIYCRIC704YASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI6IC9ufywlAMVM8TmBB1GUzFDEAEYASAAEgLNJ_D_BwE&num=1&cid=CAQS0gEABaugfQIr8JQQxj62svAfyQ7K3fZKSMQpjeJlyfPdRxcxEgkXgJ0breTuh0p3nPED9j2LaFSGxNXlR7l4cuhBAiUVUAsj5csAqvhFZ3BzztISL0IDb0W7MxMtIreOvY6eiietKQB5gHZsINpCW_Nh6QZhijilsSAltboRZSziWpTgLf14v9ep3-tXRtRr-4kLsCMI5JIPJbOhQB2InFFKngifcVX2Yfrx4ddX-QAT45cC02M9F8oXJpamrK_hiQCdjI1MAmiJgDuA26zfPtXa76gYAQ&sig=AOD64_0KrB0ESvB9o1gkVnsBzmety6hgfg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMI6IC9ufywlAMVM8TmBB1GUzFDEAEYASAAEgLNJ_D_BwE)[Take Profit Trader](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CzDspGKgBauiUHLOIm9cPxqbFmQSSs-f6hgHo27LC7BWI1Yim1TIQASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTlAU_QRilMy5GrgkqqxAcQtqflbaHpxR-beByOgQX3mikmalqBhl6HiJR7zVdNxpYf_TBnOw2h0vlBzss_DJnb21yYWBUFfHjvr0W25v5Xr-pExZOhap9hpMM0CAEPBzlgLNgwIrB-SGXOmrEdfW9yOy-4atQul7c5popXOwtp8yAibueiPWv_IWR7OE0r7U8lJ9u9uSKXW2lZWvRp_kMeCu8u5xHcIrUSV2t5uHgjwXdXL50jtWapM7AySjrqEuUX5F9sLoSvVa6KYHb2jxF12XGTno-P_u3Sqcs_sCHGhaI-nQCehtDABNzfo4nVBYgFwqGDkleAB_a5kpUDqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlibjbm5_LCUA7EJVnQPPrnWOieACgGYCwHICwGqDQJKUMgNAeoNEwjNh725_LCUAxUzxOYEHUZTMUPwDQKIDgmwDsePgPMY2BML0BUByhYCCgD4FgGAFwGyFxAYASoKOTI0NjQ0NTY0NFAGuhcCOAGqGBcJAAAAAAAv0kASCjkyNDY0NDU2NDQYAbIYCRIC704YASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI6IC9ufywlAMVM8TmBB1GUzFDEAEYASAAEgLNJ_D_BwE&num=1&cid=CAQS0gEABaugfQIr8JQQxj62svAfyQ7K3fZKSMQpjeJlyfPdRxcxEgkXgJ0breTuh0p3nPED9j2LaFSGxNXlR7l4cuhBAiUVUAsj5csAqvhFZ3BzztISL0IDb0W7MxMtIreOvY6eiietKQB5gHZsINpCW_Nh6QZhijilsSAltboRZSziWpTgLf14v9ep3-tXRtRr-4kLsCMI5JIPJbOhQB2InFFKngifcVX2Yfrx4ddX-QAT45cC02M9F8oXJpamrK_hiQCdjI1MAmiJgDuA26zfPtXa76gYAQ&sig=AOD64_0KrB0ESvB9o1gkVnsBzmety6hgfg&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMI6IC9ufywlAMVM8TmBB1GUzFDEAEYASAAEgLNJ_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWrW-3Qc9sk6lVL3iBk5rmOulpgz4VEae0M0HtkXTa2OgBzydph-i1ukZuM7Vw6aIjoXNZjvk1KEi098o74x7nUj7vtnWYPYm9eLOergeE7Da349ZPqd6h6EVjzXT9Tk4QHugQClGDoTXKexvmjMfxkBlLjgQ5jZOfwmbQm1wE7wyk9f-dloMM1sX2HBLYe6qecPN_mx1SW-uTXT7DijvP5mEEIK3sVepu68yx6G07UMiHeAn6S6kjIunzso6Nsao_PkZCkX7Mv8tyad4RnwVC3HDDSZlhBId66BgfKjR8rw-lqS29BW1UwBJn7iO1iDklTqoqdIlTf-5x3LPg6KnhqrB6JxKcIyBxbCz8ZOOyy5vwX0Kywt85Q2aUYUfuhvdo_QHCA1E39DHSruzJFqN3g3LWMBIS82nBGzl7JTYePyrYiF0_HwJ4NaGC6tQD3dakdGIBOd0N7h3zkknsQ7ngqMy-Mr7ROpkuz1oH682sVOo2BOdFaJfS7asEdqB6hDgEb-ekR91B4sUkfg4uzX1KGZLH5N6f19jqlWNwK-MdbELrAuRKRwlr8BOt_2Vpohlt2G5EiE_UFZNtXxbplgDSqaaJLv8IBy0a5Nty_hZwZ1gjJVdVCBV8Xrpezp2_4gMnKa4s24BheGoIfrD-S1AJt-wzgf4FrDfgkfVPTgErAcryaSnsbPVaxHpdL7VCUPxjwkK7OWV-Pk9210r_KY4BxOcWZrIwYZkNOafhmgeqpKfZjRnaYsnSEj54z6svCkbIuq0GjItIEKgamkbmekU3K6cCs-PTmZ_L7Cl0s0gOpmKGFUXM1N9bITgmbqvZ2Bu9ggwXvOiSpcTcl9U9VEY42v5_i6mRyaoBcQjsU8HE2w4DSzdnsiJtDsYz7iO7S8saD1wfwE234BTgBtA-C34C239bChFaDnWLM1N-GWHMr-DMoB4NurhLZZ1EJsfADHoRQR8TQ-iS5HdMlE21VOHSJPCWbUwGa6czlPUMeJUqScVNEo3GPbSy3vr1gCPha2rJ3PgsnCs3GQE_exDWaKazPqmUN_8WYB4tu80cH840JBm5lwzDWLSM1o-kszXSPp8ZQEivxCsL8CNT-rtMX3lqYvaaFqWCZC3IZp5YwVahANRuWZmz3V7wU_1yM4kifEPHcYFOLMXAAztgiLZ1EB5Ms-ixhJkDIx7I6msvJv7QPKB1AjY8EIi1Pgi98kuxbYXvU8lSDoHVDvLGPolrVoVXyoF52EWMjVBrUtcTD1m-Tw3FC0UGnq-SafcLUt7Htx0N1fNe6B_DENzp18t6OguGu1u5AoGK7R2XMz_LuGpRHFWTwmok2c9rh2MsGEzupTe8nr7RIn0UnEayS0yNt1KIAl-4nU_jGF7L9S_Ij32oW6nVsIoOkJoGvcwvB_ONg0RbejDT17GspQRl0y2TssC9DWavhYMMD4OZaLKrzgR5VJsrULcEI8WdM5Cvs8tG8UNn36bYgjDbnJnA3iolKPhEb8jEcMavgDgQYH0xYd8wOAZA7Opl0MES3tiEkkA2MbjK3-ezj1KhP8bKlNoHj3seSrp02ec_v9gsGwgdFrF98JMikJL2W25_EUpCW2AIfS67hUk9eWATvCPFIE4vixdERVniL5tg8gA984TGkuWoZtRUcWNxa5m0HAmPvQguGrLmfgHG2lJOxuloabV_UIyabWGhJZ8c6zg2Iy1FGSMZiRpgKxg6ZtuVogNalBEFGFfrDeZi5XsWsKkZ71ateH-7EKwNxTwHAJXj8G5wgu7omq9uocVzgvL7PlbI3lHdM_xuEjDbij0IAbhiIQLoM0MhG0i81jqo2nYlSuUAZCoHKE_RJZzOrZB8rrmKinS2iSthQ-IH3b_AtwaLGbx1PdbStuznjVJfxPRryUHWcKgphLchXJEsZBlprg0S4od3pIv7otzmiGSPjJiyUCztrN6IAEJzlSPTBKLQPVsyl17R9GvpB0g4CNop2vm_RFC5VeWbJeqgyuoHtHb_e161IHCJ0YGOkfcxhhNd4f0pNJzomMLa6ocMNQftDwiidFnM-j_gMmBwQ5ZjV44TtBqJnSuJPcI5vZjTOTrWE_4245huN9FsxhVJdo3pbuRcbgcl1T8gL0J59I0q6QBSKF1-XBZyLcj26aIzKZCu_thAmiTYlRvixpyymx24I4JAID4V0RoVeSJrQWQ-O7dP0K1YQntwEI3ppmYjxLUwVRaiei8XgTfL0R-P-jcVGc-Am99p-tsfJr4stq9Be0rdLVoEjYhSnb3cJHNziw6FjfbCPmrlPqfDUNjXIEEvDox3tKfRh0cyeUwNFmA89ky7uLSL9lx9HqCP1rM_6oWa8gFKeZEEsDfSNkPo1p7yZppjElbFoLmNSb0TEfF6eWOv4bOvY7ZGBkMvnML8HvRq25JtZZCHX43gg1gZGCpvOsqLGcSZrQ2UaPvhC8aaS-Jaji1t4dGGAhHlViB04R4cb&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQHDnGJNjmjw9d0olfswjurJGn3xO-_LKNpSfteB6aaV9KphhYIegbtb0j3141De4avEpLxtYXBd7n1kQKu78SGnZGDJQ)