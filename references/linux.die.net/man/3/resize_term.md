---
title: "resize_term(3): change curses terminal size - Linux man page"
source: "https://linux.die.net/man/3/resize_term"
---

# resize_term(3) - Linux man page

## Name

**is_term_resized** , **resize_term** , **resizeterm** - change the curses terminal size

## Synopsis

**#include <curses.h>**

**bool is_term_resized(int lines, int columns);  
int resize_term(int lines, int columns);  
int resizeterm(int lines, int columns);**

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">![](https://lg3.media.net/bping.php?requrl=https%3A%2F%2Flinux.die.net%2Fman%2F3%2Fresize_term&wshp=0&vgd_setup=c26&hvsid=00001778577400638025493434889686&vi=1778577400634525367&cc=HK&gdpr=0&vgd_cage=4&vgd_cdv=O3181&vgd_l2type=weaver&vgd_oreqf=one&vgd_rpth=%2Fv3%2Fadcode&r=1778577400638&vgd_wlstp=0&crid=820373074&lper=100&ssld=%7B%22QQNN%22%3A%22qC%22%2C%22QQN75%22%3A%22%22%2C%22QQ8E%22%3A%22uXu.fHA.ffi.9%22%2C%22QQQN%22%3A%22%22%2C%22QQl8E%22%3A%22%22%7D&vgd_hb_audit_2=218647138&ybn_cc_exp=0&ugd=4&vgde_bdata=JLEYv9.9u~myJLEYv9.9u~OQOeLvh9W.9u~J-MQvf~QQOeLvHiW.9F~x8OvVia9ZQuQ-X%3D3HQJ2cPFT~jMG8OOJLM8OvHF9~NejfLMGvf.u~G7OvhFuh9fWuhiffiFHXhHHWA9hfXhFFAHXHWiufAFhA9hHHAuFAF9hiXHHhuHuAAWWH9fuXWhHFXHfWiiufWXXWAfhuWHHiFHuif99WiWfi9hWiFWhhifiifuFfAHAXFXHFFXfiAHHhAi9u9fAHWHXHfiFAhFXWWui9WfWhiAWXF~jMQ7MQNv9.uf~myMYQwv9.9u~myOfEMGv9.ih~-YjMG8Ov9.9u~Q7OvFfHAhhAWX~LEQMGvF.Wh~OQeLvhXA.AA~j1Q7v%24%7Bj1Q7Mkj1y%7D~%3DVvAFXu~8EvfcBcqY~1GYvu~jM+Q7QvF~8EMGULvu~G1Q8QfvuiF~+GNvu~GO7vuhhWXhhH99~e8QMGvhFF.h~G1Q8QuvuiF~8QDJkv%24%7BLJkLJQwMNmxz7JL%7D~jMuMLzMQ7vF~G8Ov9.9u~LGYM8Ovu~O1LeLvFif~ejfLMGvu.hX~%24%7B%3Dj8Jz73Tmy%7D~8GNvu~Y-MQOvff~zQlvA~7yQvfX9-fX9%7CA99-fX9%7CAAF-fW9~7Y-vfhh~Y-GU7v9~Y-wYQvHW~Y-wYJv9~kExLJ+vu&vgd_ydspr=1&vgde_ydsp=%7B%225ON%22%3A%22NfF%22%2C%22GxNUJ7I1YJ4z7875%22%3A%22pJ1eJL%22%2C%22GxNUJ7VO4z7875%22%3A%22iiii%22%2C%22QEx%22%3A%22XuWX~%22%2C%22yE8O%22%3A%22%22%7D&vgd_bqs=6&vgd_oresf=one&prid=8PRVCXX19&cid=8CUL26IV2&wsip=170735779&vgd_hb_audit_1=8CU44R37O&mspa=0&vgd_tsce=L1227&lf=6&vgd_len=1519&vgd_end=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSoG3SlSu8bKqcawz2DgQhLB2FFDmKc3L6VviZ4kr784eDQU5bbeQlNIxBFdmya1AGpBSLm5ETCZMqK7pgl_y1FnlVVLw)

This is an extension to the curses library. It provides callers with a hook into the **ncurses** data to resize windows, primarily for use by programs running in an X Window terminal (e.g., xterm). The function **resizeterm** resizes the standard and current windows to the specified dimensions, and adjusts other bookkeeping data used by the **ncurses** library that record the window dimensions.

Most of the work is done by the inner function **resize_term** . The outer function **resizeterm** adds bookkeeping for the SIGWINCH handler. When resizing the windows, **resize_term** blank-fills the areas that are extended. The calling application should fill in these areas with appropriate data. The **resize_term** function attempts to resize all windows. However, due to the calling convention of pads, it is not possible to resize these without additional interaction with the application.

A support function **is_term_resized** is provided so that applications can check if the **resize_term** function would modify the window structures. It returns TRUE if the windows would be modified, and FALSE otherwise.

## Return Value

Except as notes, these function return the integer **ERR** upon failure and **OK** on success. They will fail if either of the dimensions are less than or equal to zero, or if an error occurs while (re)allocating memory for the windows.

## Notes

While these functions are intended to be used to support a signal handler (i.e., for SIGWINCH), care should be taken to avoid invoking them in a context where **malloc** or **realloc** may have been interrupted, since it uses those functions.

If ncurses is configured to supply its own SIGWINCH handler, the **resizeterm** function ungetch's a **KEY_RESIZE** which will be read on the next call to **getch** . This is used to alert an application that the screen size has changed, and that it should repaint special features such as pads that cannot be done automatically.

If the environment variables **LINES** or **COLUMNS** are set, this overrides the library's use of the window size obtained from the operating system. Thus, even if a SIGWINCH is received, no screen size change may be recorded. In that case, no **KEY_RESIZE** is queued for the next call to **getch** ; an **ERR** will be returned instead.

## See Also

**wresize** (3X).

## Author

Thomas Dickey (from an equivalent function written in 1988 for BSD curses).