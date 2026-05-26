---
title: vorbiscomment(1) - Linux man page
source: "https://linux.die.net/man/1/vorbiscomment"
---

# vorbiscomment(1) - Linux man page

## Name

vorbiscomment - List or edit comments in Ogg Vorbis files

## Synopsis

**vorbiscomment** [ **-l** ] *file.ogg*  
**vorbiscomment -a [ -c commentfile | -t 'name=value' ]** [ **-q** ] *in.ogg [out.ogg]*  
**vorbiscomment -w [ -c commentfile | -t 'name=value' ]** [ **-q** ] *in.ogg [out.ogg]*

## Description

**vorbiscomment** Reads, modifies, and appends Ogg Vorbis audio file metadata tags.

## Options

-a, --append
: Append comments.

-c file, --commentfile file
: Take comments from a file. The file is the same format as is output by the the -l option or given to the -t option: one element per line in 'tag=value' format. If the file is /dev/null and -w was passed, the existing comments will be removed.

-h, --help
: Show command help.

-l, --list
: List the comments in the Ogg Vorbis file.

-q, --quiet
: Quiet mode. No messages are displayed.

-t 'name=value', --tag 'name=value'
: Specify a new tag on the command line. Each tag is given as a single string. The part before the '=' is treated as the tag name and the part after as the value.

-w, --write
: Replace comments with the new set given either on the command line with -t or from a file with -c. If neither -c nor -t is given, the new set will be read from the standard input.

-R, --raw
: Read and write comments in UTF-8, rather than converting to the user's character set.

-V, --version
: Display the version of vorbiscomment.

## Examples

To just see what comment tags are in a file:

vorbiscomment -l file.ogg

To edit those comments:

vorbiscomment -l file.ogg > file.txt  
[edit the comments in file.txt to your satisfaction]  
vorbiscomment -w -c file.txt file.ogg newfile.ogg

To simply add a comment:

vorbiscomment -a -t 'ARTIST=No One You Know' file.ogg newfile.ogg

To add a set of comments from the standard input:

vorbiscomment -a file.ogg  
ARTIST=No One You Know  
ALBUM=The Famous Album  
<ctrl-d>

## Tag Format

See [http://xiph.org/ogg/vorbis/doc/v-comment.html](http://xiph.org/ogg/vorbis/doc/v-comment.html) for documentation on the Ogg Vorbis tag format, including a suggested list of canonical tag names.

## Authors

Program Authors:
: Michael Smith <[msmith@xiph.org](mailto:msmith@xiph.org)>  
  Ralph Giles <[giles@xiph.org](mailto:giles@xiph.org)>

Manpage Author:
: Christopher L Cheney <[ccheney@debian.org](mailto:ccheney@debian.org)>

## See Also

***[oggenc](https://linux.die.net/man/1/oggenc)** (1)* , ***[oggdec](https://linux.die.net/man/1/oggdec)** (1)* , ***[ogg123](https://linux.die.net/man/1/ogg123)** (1)* , ***[ogginfo](https://linux.die.net/man/1/ogginfo)** (1)*

## Referenced By

**[oggz-comment](https://linux.die.net/man/1/oggz-comment)** (1)