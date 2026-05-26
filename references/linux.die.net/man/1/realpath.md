---
title: realpath(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/realpath"
---

# realpath(1) - Linux man page

## Name

realpath - return the canonicalised absolute pathname

## Synopsis

**realpath** [ **-s** | **--strip** ] [ **-z** | **--zero** ] *filename ...* **  
realpath --h** | **--help  
realpath --v** | **--version**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPWm70sXtz5jLWY5JNV63-A&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTd33F8k-zzrcwroJY-FMj1b3VfRX7WYFh8oEj8_iche2BVOlPU2HYTJH5A2AOfE4kw_tSBS_-5OniXtB3xp2kiQWX8NQ)

**realpath** converts each *filename* argument to an absolute pathname, which has no components that are symbolic links or the special **.** or **..** directory entries. (See **[realpath](https://linux.die.net/man/3/realpath)** (3) for more information.)  
Each path component in the *filename* must exist, otherwise **realpath** will fail and non-zero exit status will be returned.  
Please note that mostly the same functionality is provided by the '-e' option of the **[readlink](https://linux.die.net/man/1/readlink)** (1) command.

When the **-s** option is used **realpath** only removes the **.** and **..** directories, but not symbolic links from *filename* . If the given *filename* argument is relative (i.e. does not start with ' */* '), **realpath -s** prepends to it the current directory name as obtained from the **[getcwd](https://linux.die.net/man/2/getcwd)** (2) system call before further processing.

Each converted pathname is output to the standard output, on its own line.

## Options

**-s** , **--strip**

: Only strip **.** and **..** , components, but do not resolve symbolic links.

**-z** , **--zero**
: Separate output filenames with the null character instead of newline, so it can be used with the ' *-0* ' option of **[xargs](https://linux.die.net/man/1/xargs)** (1).

**-h** , **--help**
: Print short usage information.

**-v** , **--version**
: Show **realpath** 's version number.

## Examples

For the examples below let's suppose that */usr/bin/X11* is a symbolic link, pointing to directory */usr/bin* .

**Example 1**

Regardless of what the current directory is
: 
  ```
  realpath   /../usr/bin/X11/./xterm
  ```

prints
: 
  ```
  /usr/bin/xterm
  ```

but
: 
  ```
  realpath -s   /../usr/bin/X11/./xterm
  ```

outputs
: 
  ```
  /usr/bin/X11/xterm
  ```

**Example 2**

When the current directory is */usr/bin/X11* (which is still a symbolic link to */usr/bin* ), the output of both
: 
  ```
  realpath   ./xterm
  ```

and
: 
  ```
  realpath  -s   ./xterm
  ```

will be
: 
  ```
  /usr/bin/xterm
  ```

**Example 3**

Providing that the current directory is */home/user* (and the directory exists before and during the realpath run), the command
: 
  ```
  realpath   ../path/to/some/./non-existent/./directory/../or/../file
  ```

will fail with the following error
: 
  ```
  ../path/to/some/./non-existent/./directory/../or/../file: No such file or directory
  ```

but
: 
  ```
  realpath -s   ../path/to/some/./non-existent/./directory/../or/../file
  ```

will return
: 
  ```
  /home/path/to/some/non-existent/file
  ```

## Exit Status

**realpath** returns a zero exit code when *all* pathnames were successfully converted.  
In case of any errors (e.g. missing or unavailable directories in the path), **realpath** prints error message to stderr and returns a non-zero exit code.

## See Also

**[basename](https://linux.die.net/man/1/basename)** (1), **[dirname](https://linux.die.net/man/1/dirname)** (1), **[readlink](https://linux.die.net/man/1/readlink)** (1), **chase** (1), **[realpath](https://linux.die.net/man/3/realpath)** (3)

## Bugs

Hopefully none :)  
If you find some, please report them via the normal Debian bug reporting system, see the file */usr/share/doc/debian/bug-reporting.txt* in the package doc-debian or the **reportbug** (1) man page.

## Author

Originally written by Lars Wirzenius <[liw@iki.fi](mailto:liw@iki.fi)>, as a part of the dwww package. Robert Luberda <[robert@debian.org](mailto:robert@debian.org)> currently maintains and extends it.

realpath is licensed via the GNU General Public License. While it has been written for Debian, porting it to other systems is strongly encouraged.