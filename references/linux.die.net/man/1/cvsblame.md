---
title: cvsblame(1) - Linux man page
source: "https://linux.die.net/man/1/cvsblame"
---

# cvsblame(1) - Linux man page

## Name

cvsblame - Shows a blame-annotated representation of a CVS controlled file in Konqueror.

## Synopsis

cvsblame <filename>

## Description

cvsblame opens Konqueror to display the output of cvs annotate of a cvs controlled file. When the mouse is on a revision number shown in the second column, a popup with the respective log message appears.

In the popup, a proper mailto: link to the author of a revision can be created as follows: In your home directory, make a file .cvsblame. In that file, enter for each repository you are working with a line like

```
accounts :pserver:gehrmab@cvs.kde.org:/home/kde /home/bernd/.kdeaccounts
```

where the accounts file contains a simple list of cvs usernames in the first column and the respective mail address in the second.

## Bugs

Does not really work for filenames which are not in the current directory

Is a hack. Really.

## Author

Bernd Gehrmann <[bernd@physik.hu-berlin.de](mailto:bernd@physik.hu-berlin.de)>

## Referenced By

**[cvsrevertlast](https://linux.die.net/man/1/cvsrevertlast)** (1)