---
title: svn-bisect(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/svn-bisect"
---

# svn-bisect(1) - Linux man page

## Name

svn-bisect

## Synopsis

```
$ svn-bisect --min 25000 --max 26000 start
$ svn-bisect bad
$ svn-bisect bad
$ svn-bisect good
[etc etc]
$ svn-bisect reset
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEN-MDvg6hdkh8jMGShFtRe4&pixel=true) ![https://img.kwcdn.com/product/open/5b5e3822feec402c827881fe61c9cd8e-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/5b5e3822feec402c827881fe61c9cd8e-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRo5U2LHSj1Z_11ynoGfVjT-nJkBeTA4yiG58siWJhgJJ8m1nD4NZuSS8CD_yyoq2SKhiSHsi2jJsehbAyHw3dnMoFy2Q)

This tool's purpose is to help you determine which revision of a subversion repository contains a change. It does this by employing a binary search. It will manage the current revision of your checkout directory, and narrow in on the target revision, as you give it clues about the current revision such as "before" (this revision is before the one you want) or "after" (this revision is after the one you want).

Start a bisect session with the "start" command. Then, walk the binary tree by using the "before" and "after" commands. When you are done, the tool will tell you the target revision.

The most common usage scenario is finding out which rev a bug was introduced in. For this purpose, some command aliases have been added: if the current revision contains the bug, you can use the "bad" command (meaning, this revision is "after" the change you want to find), otherwise use the "good" command (meaning, this revision is "before" the change you want to find).

All commands should be run from within a subversion checkout directory. After a "svn-bisect start", all subsequent svn-bisect commands need to be run from that same directory.

## Options

Options MUST be specified before subcommands, on the command line. Options specified after the subcommand will be passed to the subcommand; this is currently only useful for the "run" subcommand.

--help
: Use anywhere. Output a command list, or specific help for the given command.

--version
: Use anywhere. Tells you my version number.

--verbose
: Use anywhere. Enable some additional informational output.

--min
: Use with "start". Specify the beginning revision of the range.

--max
: Use with "start". Specify the ending revision of the range.

--back
: Use with "reset". Restores the original repository version.

## Subcommands

**start**

```
svn-bisect [--min M] [--max N] start
```

Start a new bisect session. If --min isn't specified, you can specify it later with the "good" command. If --max isn't specified, you can specify it later with the "bad" command.

**after**

```
svn-bisect after [revision]
or: svn-bisect bad [revision]
```

Inform svn-bisect that the specified revision is *after* the change we're looking for. If you don't specify a revision number, the current revision of the working tree is used. If you are looking for the rev which introduced a bug (which is the common case), the alias "bad" might be easier to remember.

**before**

```
svn-bisect before [revision]
or: svn-bisect good [revision]
```

Inform svn-bisect that the specified revision is *before* the change we're looking for. If you don't specify a revision number, the current revision of the working tree is used. If you are looking for the rev which introduced a bug (which is the common case), the alias "good" might be easier to remember.

**skip**

```
svn-bisect skip [<rev> [<rev>...]]
```

Tell svn-bisect to skip the specified revision. If no revision is specified, the current version of the working tree is used. Do this if you can't determine whether the current revision is bad or good, if, for instance, some other issue prevents it from compiling successfully.

You may specify more than one revision, and they will all be skipped.

**unskip**

```
svn-bisect unskip <rev> [<rev>...]
```

Tell svn-bisect to no longer skip the specified revision. You must specify at least one revision to unskip. If you specify more than one, they will all be unskipped.

**run**

```
svn-bisect run <command> [arguments...]
```

Runs a command repeatedly to automate the bisection process.

Examples:

```
svn-bisect run ./mytest.sh
svn-bisect run test ! -f file
```

We run the command and arguments until a conclusion is reached. The command (usually a shell script) tells us about the current revision by way of its return code. The following return codes are handled:

```
0: This revision is before the change we're looking for
1-124, 126-127: This revision includes the change we're looking for
125: This revision is untestable and should be skipped
any other value: The command failed to run, abort bisection.
```

In other words, "run" will automatically find the last revision for which the given command returns success. (Keep in mind that in the shell, "0" means "success".)

The normal caveats apply. In particular, if your script makes any changes, don't forget to clean up afterwards.

**reset**

```
svn-bisect reset
```

Clean up after a bisect, and return the repository to the revision it was at before you started.

**help**

```
svn-bisect help
svn-bisect help start
```

Gives you some useful descriptions and usage information.

## Example

...Because, you know, no software documentation is complete without a flashy screenshot, these days.

So, lets say you were wondering when the subversion project added the "Last Changed Rev:" line to the output of "svn info". Determining the existence of this change is a straightforward matter of searching for the text string... if a result was found, the current revision is "after", otherwise it was "before". So a bisect looks like this:

```
$ svn co http://svn.collab.net/repos/svn/trunk/subversion
[snip lots of svn checkout spam]
Checked out revision 30958.

$ cd subversion

$ ack --nocolor --nogroup 'Last Changed Rev'
svn/info-cmd.c:351:    SVN_ERR(svn_cmdline_printf(pool, _("Last Changed Rev: %ld\n"),

$ date
Fri May  2 12:52:20 PDT 2008

$ svn-bisect start
$ svn-bisect before 0
$ svn-bisect after
There are 13853 revs left in the pool.  Choosing r15480.

$ ack --nocolor --nogroup 'Last Changed Rev'
clients/cmdline/info-cmd.c:137:    SVN_ERR (svn_cmdline_printf (pool, _("Last Changed Rev: %ld\n"),

$ svn-bisect after
There are 6926 revs left in the pool.  Choosing r6010.

$ ack --nocolor --nogroup 'Last Changed Rev'
clients/cmdline/info-cmd.c:158:    printf ("Last Changed Rev: %" SVN_REVNUM_T_FMT "\n", entry->cmt_rev);

$ svn-bisect after
There are 3463 revs left in the pool.  Choosing r2481.

$ ack --nocolor --nogroup 'Last Changed Rev'
clients/cmdline/info-cmd.c:153:    printf ("Last Changed Rev: %" SVN_REVNUM_T_FMT "\n", entry->cmt_rev);

$ svn-bisect after
There are 1731 revs left in the pool.  Choosing r1168.

$ ack --nocolor --nogroup 'Last Changed Rev'

$ svn-bisect before
There are 865 revs left in the pool.  Choosing r1800.

$ ack --nocolor --nogroup 'Last Changed Rev'

$ svn-bisect before
There are 432 revs left in the pool.  Choosing r2127.

$ ack --nocolor --nogroup 'Last Changed Rev'
clients/cmdline/info-cmd.c:161:        printf ("Last Changed Rev: %" SVN_REVNUM_T_FMT "\n", entry->cmt_rev);

$ svn-bisect after
There are 216 revs left in the pool.  Choosing r1961.

$ ack --nocolor --nogroup 'Last Changed Rev'
clients/cmdline/info-cmd.c:161:        printf ("Last Changed Rev: %" SVN_REVNUM_T_FMT "\n", entry->cmt_rev);

$ svn-bisect after
There are 108 revs left in the pool.  Choosing r1881.

$ ack --nocolor --nogroup 'Last Changed Rev'
clients/cmdline/info-cmd.c:161:        printf ("Last Changed Rev: %" SVN_REVNUM_T_FMT "\n", entry->cmt_rev);

$ svn-bisect after
There are 54 revs left in the pool.  Choosing r1845.

$ ack --nocolor --nogroup 'Last Changed Rev'
clients/cmdline/info-cmd.c:150:        printf ("Last Changed Rev: %ld\n", entry->cmt_rev);

$ svn-bisect after
There are 27 revs left in the pool.  Choosing r1827.

$ ack --nocolor --nogroup 'Last Changed Rev'
clients/cmdline/info-cmd.c:150:        printf ("Last Changed Rev: %ld\n", entry->cmt_rev);

$ svn-bisect after
There are 13 revs left in the pool.  Choosing r1809.

$ ack --nocolor --nogroup 'Last Changed Rev'
clients/cmdline/info-cmd.c:153:            printf ("Last Changed Rev: %ld\n", entry->cmt_rev);

$ svn-bisect after
There are 6 revs left in the pool.  Choosing r1806.

$ ack --nocolor --nogroup 'Last Changed Rev'

$ svn-bisect before
There are 2 revs left in the pool.  Choosing r1808.

$ ack --nocolor --nogroup 'Last Changed Rev'

$ svn-bisect before
This is the end of the road!  The change occurred in r1809.

$ svn log -r1809
------------------------------------------------------------------------
r1809 | rooneg | 2002-04-27 12:23:38 -0700 (Sat, 27 Apr 2002) | 30 lines

As requested by cmpilato in issue #676, add an 'svn info' command, which
prints out the contents of the svn_wc_entry_t for a given versioned resource.

* CHANGES
  note the addition of the 'svn info' command.

* subversion/clients/cmdline/cl.h
  add declaration for svn_cl__info.

* subversion/clients/cmdline/info-cmd.c
  new file implementing the info command.

* subversion/clients/cmdline/main.c
  hook up the info command.

* subversion/clients/cmdline/man/svn.1
  document the info command.

* subversion/tests/clients/cmdline/getopt_tests_data/svn--help_stdout
  update for the addition of info command.

* subversion/tests/clients/cmdline/getopt_tests_data/svn_help_stdout
  ditto.

* subversion/tests/clients/cmdline/getopt_tests_data/svn_stderr
  ditto.

* tools/dev/bash_completion
  add 'info' to the tab completion.

------------------------------------------------------------------------

$ date
Fri May  2 12:56:00 PDT 2008
```

So, there it is. In 4 minutes, we've learned that "Last Changed Rev:" has been in there since the inception of the "svn info" command itself, back in 2002.

## Requirements

This tool requires:

* A computer

* A brain

* An installation of Perl, version 5.8 or above

* The IO::All module, installed from CPAN

* The YAML::Syck module, installed from CPAN

* The "svn" command somewhere in your PATH , executable by the current user

* A svn checkout with some history to bisect.

## Author

```
Mark Glines <mark-cpan@glines.org>
```

## Repository

Browser: <[http://github.com/Infinoid/svn-bisect/](http://github.com/Infinoid/svn-bisect/)> Clone: <git://github.com/Infinoid/svn-bisect.git>

## Thanks

* Thanks to the git-bisect **author** (s), for coming up with a user interface that I actually like.

* Thanks to Will Coleda for inspiring me to actually write and release this.

* Thanks to the Parrot project for having so much random stuff going on as to make a tool like this necessary.

## See Also

App::SVNBinarySearch by Will Coleda: <[http://search.cpan.org/dist/App-SVNBinarySearch/](http://search.cpan.org/dist/App-SVNBinarySearch/)>

## Copyright And License

This software is copyright (c) 2008 Mark Glines.

It is distributed under the terms of the Artistic License 2.0. For details, see the " LICENSE " file packaged alongside this tool.