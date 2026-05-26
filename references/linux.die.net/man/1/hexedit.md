---
title: hexedit(1) - Linux man page
source: "https://linux.die.net/man/1/hexedit"
---

# hexedit(1) - Linux man page

## Name

hexedit - view and edit files in hexadecimal or in ASCII

## Synopsis

*hexedit* [-s | --sector] [-m | --maximize] [-h | --help] [filename]

## Description

*hexedit* shows a file both in ASCII and in hexadecimal. The file can be a device as the file is read a piece at a time. You can modify the file and search through it.

## Options

*-s, --sector*
: Format the display to have entire sectors.

*-m, --maximize*
: Try to maximize the display.

*-h, --help*
: Show the usage.

## COMMANDS (quickly)

### Moving

```
<, > :  go to start/end of the file
Right:  next character
Left:   previous character
Down:   next line
Up:     previous line
Home:   beginning of line
End:    end of line
PUp:    page forward
PDown:  page backward
```

### Miscellaneous

```
F2:     save
F3:     load file
F1:     help
Ctrl-L: redraw
Ctrl-Z: suspend
Ctrl-X: save and exit
Ctrl-C: exit without saving
Tab:    toggle hex/ascii
Return: go to
Backspace: undo previous character
Ctrl-U: undo all
Ctrl-S: search forward
Ctrl-R: search backward
```

### Cut&Paste

```
Ctrl-Space: set mark
Esc-W:  copy
Ctrl-Y: paste
Esc-Y:  paste into a file
Esc-I:  fill
```

## COMMANDS (full and detailed)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUHserCncDHlah6bOixRYtYOt4iqM1mg2waLcDZw158do4N1jkHJ5HolG2NR4Bb9Twyw-UQs05kw8ssQTL58Vb07ye6ctYyW00rZisBz6MzXpo4fN7oH3dE5DCWwhikeHKJNJhOErjbnRR2sqxej9JLywW81GXM8lpYKQWRqDAYsrgLa5-RsPteSDTgCP_M40lX03vQA7U1zUt1ysoZYUDk1AIZPlajxOshpJiboVzmWFK-NXcp1Wt2zEl5tGIhIC6wNiLNrtngYpMzA8N51YBZmd_JQ8hBshdCnKVXs7ZJ-gkT1Z6zzRaos0QtakkjqTBDIMVbj_V7sEYPnyvGR87BEo3nM5oorvSlI98MCy1eOGnpiqiWsM6RiCvBD_rOXvvnON2a4KIsTAbdscG2nWuMBJGl_kp8EyktO1cFH2YMBwhVzONh-iRZ781_N_-yfAxRFJv0u9Nz7nn5owhdnPXrJUlxm0ozMEiR84oj8JgweVu45dYiSW6qCrbmaHsha8jE3_WX1GPHutpf6achvtFft47XBbaAlKeg6OiiE8zaRPSP-SuCyGiJu4Ovklg-bBOs-TEB3CjrrVOJsrbTfdTx9N9dSiyf0WR_Vdj4YvglwaIO9aWGZDsMLyTxZdWbipxDSakzvI-CIP2PeFdZp6fhCBo401NSMaUkOXC4MXCF7uexXtiTd289fR4KBNM9UV8MWuO90C6KhJnw-eFdTk4laSWku-Dh1nFWjKLBONtLdiBpVmgNY0EsXGO2i0B0inS2hCsYUmWL7QXQnHzWzfnr8ca9Sr93ktlm1YM_6ybmZ8fSEkk4B89jXlAyrQQU5p64a2iyVZFTQZWwMajBMDdIH1SXzewu90kAGoLHlN7aPQ5_9rb88wWkGu-uSjHqhqXQwFGCZsYbWyY7bKvm6vszydkep0p7Tr_MDI7HTcVsmrTbKA19QYrdM3jrCzI7I9IHbuxnrYAmsYD6Upp02oEi-UPCf9paRmnFmMyvAQMWbMsptn65-2yEjBLL0JrtAPjQTNyhdDqfhL7noRfTCXpGEN8PUimTXMslZAZ2JwDiWvK87I_fcMJrcjyQ_f9c-r5LXxwlf8ITLxZ9xz6Jn6YofigXQpchMfijrlZiYOdwZHveqZtf5fch3KbEuyb4bN4hlV5ARc2tV3L4xkDsmMLWuPizs_eEOeZkGctjxtJzslfTLQXmCAJZxIsCnS4LFRzAxEuXmL2UuMiu8gHAmHuTI8dUhxZInlMWJX7qUjbb9Dp2-a3W7qcJ8LdZaOBzzFbMC_4xxTbWFnhOQkWJMFrFwVb2p6co2xSbcqG0z-VVa3iAsW2w0tFkJ8jCDmpIUiTp9ubN3RsYjkcIYYdyoUMm_Le_d7EfjP662S_phltrMX8GIQTETKOWpE7UjAX5CaYSEwnQPyrYucIMMBDH3Lrm-XmvH_GrYG_yL1aPErvJXFNZJAwWMjVOp85yqQTpsouWvt2ngMQLq7DDqJUyvM7_VJ9NIDni0y8fpSmJg62pFGik6Qv3FkXSta59BuJCYCbUhd6Jj5jGazBN2wP29PdOXQAIQ3H_DEX4hVgXSqk0e54y0xLSJ9M-yMH6kX-nm583jKv-J_doaASHOkKZRZYoMaLtYjjiKAep0KvK8nZBhjqYbuDoPEu6fuQBV5L36lLFGEo-bjFsQEVpfvZuEM2TPRHrWdxOMICsXJp7vwo8GemYIDiWirX8XDdiV67xMy2MkknY3OAAjWWyf8oC0VwBwt-7DYJXWF3vrMganH30_pQEUcmVh9h6dE-kUim5kLhoKm-DS4pCRvkvUJWxbFsS3PlP8CMxqp8f7lhkz3S0X9ZX0AsN9qyrjX_iSswJdOgJ241JfCw4qO57QpF1xAY8uZMZn7oPceNJsIc9ysHWDpmRcKo5LdqzfZ5AvzKHjJxPTUBAzJ-5RyxphNndZdJC0qvqLccEUHBhkxEb1g9LvpiYm9fUbtJiRhzyiC6v0B0ShD79QYtPqjhNxzMm9HUreeZGsaPMiWqDHCyKbQ3iJ6aYVfpcev3gNwcYaV3RThlR9cPjhnN12m0VsyRvcnPTTw0zsZ__GiKH-HPXr_TMEhSh2IvqP7NSGdUY-FavOeaz9Re9HG4oqU6jf9vKTRqIKnnc7OlcZMyTy7JcK-EdTFCtMdvbmrJkmSh9JyA78HWNMJdqQcYJkWZ76132w11iJ0WAZoWSsLgHqx4xfXwf6k3OOsTxScVQipUhEv5uid0s2MOCHWLuCCfCTYJQZFwxap8KoyUs91yuhX2B9ENCwiK8rYcUj5KBj-UDtkvgRV-ZrL5AKuV948dqicnmHQPswj2BKWBb7YLY-rcufD9ueUQsvWyQnAbFyCkXj_lYYQQOyNyj9FQ3dlBtDSpW-vdfeOyaIV5qu36OYfrA74SMo844vitusMcQLrxaITz0ZNcUJbkiCATuISwZUsH0Q4w9gL_LJUSse94wMFjJpiiwOzsIWptZI91btvzOWxPfHYG9O5xLkxQCxZoizvP5-baCVA&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQPrveVBu4zBO4ogylVNol0S2MevUb8w9omb7W_GVu6HqnnPjKCRplh8LUMtFSjfakmi3QxWjO-klUtsO9Rfk6KnpumBg) o *Right-Arrow* , *Left-Arrow* , *Down-Arrow* , *Up-Arrow* - move the cursor.  
o *Ctrl+F* , *Ctrl+B* , *Ctrl+N* , *Ctrl+P* - move the cursor.  
o *Ctrl+Right-Arrow* , *Ctrl+Left-Arrow* , *Ctrl+Down-Arrow* , *Ctrl+Up-Arrow* - move n times the cursor.  
o *Esc+Right-Arrow* , *Esc+Left-Arrow* , *Esc+Down-Arrow* , *Esc+Up-Arrow* - move n times the cursor.  
o *Esc+F* , *Esc+B* , *Esc+N* , *Esc+P* - move n times the cursor.  
o *Home* , *Ctrl+A* - go the beginning of the line.  
o *End* , *Ctrl+E* - go to the end of the line.  
o *Page up* , *Esc+V* , *F5* - go up in the file by one page.  
o *Page down* , *Ctrl+V* , *F6* - go down in the file by one page.  
o *<* , *Esc+<* , *Esc+Home* - go to the beginning of the file.  
o *>* , *Esc+>* , *Esc+End* - go to the end of the file (for regular files that have a size).  
o *Ctrl+Z* - suspend hexedit.  
o *Ctrl+U* , *Ctrl+_* , *Ctrl+/* - undo all (forget the modifications).  
o *Ctrl+Q* - read next input character and insert it (this is useful for inserting control characters and bound keys).  
o *Tab* , *Ctrl+T* - toggle between ASCII and hexadecimal.  
o */* , *Ctrl+S* - search forward (in ASCII or in hexadecimal, use *TAB* to change).  
o *Ctrl+R* - search backward.  
o *Ctrl+G* , *F4* - go to a position in the file.  
o *Return* - go to a sector in the file if *--sector* is used, otherwise go to a position in the file.  
o *Esc+L* - display the page starting at the current cursor position.  
o *F2* , *Ctrl+W* - save the modifications.  
o *F1* , *Esc+H* - help (show the man page).  
o *Ctrl+O* , *F3* - open another file  
o *Ctrl+L* - redisplay (refresh) the display (usefull when your terminal screws up).  
o *Backspace* , *Ctrl+H* - undo the modifications made on the previous byte.  
o *Esc+Ctrl+H* - undo the modifications made on the previous bytes.  
o *Ctrl+Space* , *F9* - set mark where cursor is.  
o *Esc+W* , *Delete* , *F7* - copy selected region.  
o *Ctrl+Y* , *Insert* , *F8* - paste (yank) previously copied region.  
o *Esc+Y* , *F11* - save previously copied region to a file.  
o *Esc+I* , *F12* - fill the selection with a string  
o *Esc+T* - truncate the file at the current location  
o *Ctrl+C* - unconditional quit (without saving).  
o *F10* , *Ctrl+X* - quit.

For the *Esc* commands, it sometimes works to use *Alt* instead of *Esc* . Funny things here (especially for froggies :) egrave = Alt+H , ccedilla = Alt+G, Alt+Y = ugrave.

### Modeline

At the bottom of the display you have the modeline (copied from emacs). As in emacs, you have the indications --, ** and %% meaning unmodified, modified and read-only. Then you have the name of the file you're currently editing. Next to it is the current position of the cursor in the file followed by the total file size. The total file size isn't quite correct for devices.  
While in --sector mode, it shows the sector the cursor is in.

### Editing

You can edit in ASCII or in hexadecimal. You can switch between the two with *Tab* . When the file is read-only, you can't edit it. When trying to edit a read-only file, a message (''File is read-only'') tells you it is non-writable.  
The modifications are shown in bold until they are saved. The modeline indicates whether you have modified the file or not.  
When editing in hexadecimal, only *0* , *1* ,..., *9* , *a* , *b* ,..., *f* , *A* , *B* ,... *F* are legal. Other keys are unbound. The first time you hit an unbound key, the help pops up. It won't pop again unless you call the help directly (with *F1* ).  
When editing in ascii, you can find it difficult to enter characters like */* which are bound to a function. The solution is to use the quoted insert function *Ctrl+Q* , the key after the quoted insert function is not processed by *hexedit* (like emacs' quoted-insert, or like the \ character in C).

### Searching

You can search for a string in ASCII or in hexadecimal. You can switch between the two with *Tab* . If the string is found, the cursor is moved to the beginning of the matching location. If the search failed, a message (''not found'') tells you so. You can cancel the search by pressing a key.  
The search in hexadecimal is a bit confusing. You must give a hexadecimal string with an even number of characters. The search can then be done byte by byte. If you want to search a long number (eg: a 32 bit number), you must know the internal representation of that number (little/big endian problem) and give it the way it is in memory. For example, on an Intel processor (little endian), you must swap every bytes: 0x12345678 is written 0x78563412 in memory and that's the string you must give to the search engine.  
Before searching you are asked if you want to save the changes, if the file is edited.

### Selecting, copying, pasting, filling

First, select the part of the buffer you want to copy: start setting the mark where you want. Then go to the end of the area you want to copy (you can use the go to function and the search functions). Then copy it. You can then paste the copied area in the current file or in another file.

You can also fill the selected area with a string or a character: start choosing the block you want to fill in (set mark then move to the end of the block), and call the fill function ( *F12* ). *hexedit* ask you the string you want to fill the block with.  
The code is not tuned for huge filling as it keeps the modifications in memory until you save them. That's why *hexedit* will warn you if you try to fill in a big block.

When the mark is set, the selection is shown in reverse mode.  
Be aware that the copied area contains the modifications done at the time of the copy. But if you undo the modifications, it does not change the content of the copy buffer. It seems obvious but it's worth saying.

### Scrolling

The scrolling is different whether you are in *--sector* mode or not. In normal mode, the scrolling is line by line. In sector mode, the scrolling is sector by sector. In both modes, you can force the display to start at a given position using *Esc+L* .

## See Also

***[od](https://linux.die.net/man/1/od)** (1)* , ***hdump** (1)* , ***[hexdump](https://linux.die.net/man/1/hexdump)** (1)* , ***bpe** (1)* , ***hexed** (1)* , ***beav** (1)* .

## Author

Pixel (Pascal Rigaux) <[pixel@merd.net](mailto:pixel@merd.net)>,  
Home page is <[http://merd.net/pixel/](http://merd.net/pixel/)>.

## Unrestrictions

*hexedit* is Open Source; anyone may redistribute copies of *hexedit* to anyone under the terms stated in the GNU General Public License.

You can find *hexedit* at  
<[http://merd.net/pixel/hexedit-1.2.10.src.tgz](http://merd.net/pixel/hexedit-1.2.10.src.tgz)> and  
<[http://merd.net/pixel/hexedit-1.2.10.bin.i386.dynamic.tgz](http://merd.net/pixel/hexedit-1.2.10.bin.i386.dynamic.tgz)>.

## Todo

Anything you think could be nice...

## Limitations

There are problems with the curses library given with Redhat 5.0 that make *hexedit* think the terminal is huge. The result is that hexedit is not usable.

The shortcuts work on some machines, and not on others. That's why there are many shortcuts for each function. The Ctrl+Arrows and the Alt+. do not work work as they should most of the time. On SUNs, you must do Ctrl+V-Ctrl+V instead of Ctrl+V (!); and the Alt key is the diamond one.

While searching, it could be interesting to know which position the search has reached. It's always nice to see something moving to help waiting.

The hexadecimal search could be able to search modulo 4 bits instead of 8 bits. Another feature could be to complete padd odd length hexadecimal searches with zeros.

## Bugs

I have an example where the display is completly screwed up. It seems to be a bug in ncurses (or maybe in xterm and rxvt)?? Don't know if it's me using ncurses badly or not... It seems to happen when *hexedit* leaves only one space at the end of the lines... If anyone has a (or the) solution, please tell me!

If you have any problem with the program (even a small one), please do report it to me. Remarks of any kind are also welcome.

## Referenced By

**[guestfish](https://linux.die.net/man/1/guestfish)** (1)