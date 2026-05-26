---
title: mvwhline_set(3) - Linux man page
source: "https://linux.die.net/man/3/mvwhline_set"
---

# mvwhline_set(3) - Linux man page

## Name

**border_set** , **wborder_set** , **box_set** , **hline_set** , **whline_set** , **mvhline_set** , **mvwhline_set** , **vline_set** , **wvline_set** , **mvvline_set** , **mvwvline_set** - create **curses** borders or lines using complex characters and renditions

## Synopsis

**#include <curses.h>**

**int border_set( const cchar_t *** *ls* , **const cchar_t *** *rs* , **const cchar_t *** *ts* , **const cchar_t *** *bs* , **const cchar_t *** *tl* , **const cchar_t *** *tr* , **const cchar_t *** *bl* , **const cchar_t *** *br* **);  
int wborder_set( WINDOW *win** , **const cchar_t *** *ls* , **const cchar_t *** *rs* , **const cchar_t *** *ts* , **const cchar_t *** *bs* , **const cchar_t *** *tl* , **const cchar_t *** *tr* , **const cchar_t *** *bl* , **const cchar_t *** *br* **);  
int box_set( WINDOW *win** , **const cchar_t *** *verch* , **const cchar_t *** *horch* **);  
int hline_set( const cchar_t *** *wch* , **int** *n* **);  
int whline_set( WINDOW *** *win* , **const cchar_t *** *wch* , **int** *n* **);  
int mvhline_set( int** *y* , **int** *x* , **const cchar_t *** *wch* , **int** *n* **);  
int mvwhline_set( WINDOW *** *win* , **int** *y* , **int** *x* , **const cchar_t *** *wch* , **int** *n* **);  
int vline_set( const cchar_t *** *wch* , **int** *n* **);  
int wvline_set( WINDOW *** *win* , **const cchar_t *** *wch* , **int** *n* **);  
int mvvline_set( int** *y* , **int** *x* , **const cchar_t *** *wch* , **int** *n* **);  
int mvwvline_set( WINDOW *** *win* , **int** *y* , **int** *x* , **const cchar_t *** *wch* , **int** *n* **);**

## Description

The **border_set** and **wborder_set** functions draw a border around the edges of the current or specified window. These functions do not change the cursor position, and do not wrap.

Other than the window, each argument is a complex character with attributes:

: *ls* - left side, *  
  rs* - right side, *  
  ts* - top side, *  
  bs* - bottom side, *  
  tl* - top left-hand corner, *  
  tr* - top right-hand corner, *  
  bl* - bottom left-hand corner, and *  
  br* - bottom right-hand corner.

If any of these arguments is zero, then the corresponding default values (defined in **curses.h** ) are used instead:
: **WACS_VLINE** , **  
  WACS_VLINE** , **  
  WACS_HLINE** , **  
  WACS_HLINE** , **  
  WACS_ULCORNER** , **  
  WACS_URCORNER** , **  
  WACS_LLCORNER** , and **  
  WACS_LRCORNER** .

**box_set(** *win* , *verch* **,** *horch* **);** is a shorthand for the following call:

**wborder_set(** *win* **,** *verch* **,** *verch* **,** *horch* **,** *horch* **, NULL, NULL, NULL, NULL);**

The ***line_set** functions use *wch* to draw a line starting at the current cursor position in the window. The line is at most *n* characters long or as many as fit into the window. The current cursor position is not changed.

The **hline_set** , **mvhline_set** , **mvwhline_set** , and **whline_set** functions draw a line proceeding toward the last column of the same line.

The **vline_set** , **mvvline_set** , **mvwvline_set** , and **wvline_set** functions draw a line proceeding toward the last line of the window.

## Notes

Note that **border_set** , **hline_set** , **mvhline_set** , **mvvline_set** , **mvwhline_set** , **mvwvline_set** , and **vline_set** may be macros.

## Return Values

Upon successful completion, these functions return **OK** . Otherwise, they return **ERR** .

Functions using a window parameter return an error if it is null.

## See Also

**ncurses** (3X), **curs_border** (3X), **curs_outopts** (3X)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUZ72AW8YG1HO6EjWAAt9xfeLmRl7OImmjdR4TDbE6UTDuLPNhwA5dZ8ypovxkUN1bMx_30nZ219nY5M_upwW7y6zXTmsIGolxKe0aR-XgXycXcikD7vo0-U0V44F-9hm2rnIdfFCxp9TPNnoA4eO3GF9e0s1JZJTwyPj513VW1FRO7--RhEosbuJgDoCZjIpm6W2CbovilZcqOF5LOriHw_g_VsNVVtGdOx095PQP49-vT0cBMTGdjVS5iCvk_rG8NftqvQ3gP7uKLdK2bvqhIvFHte0v7HQzb0fp0xCA-GAysmVltK_RrghQDbuvZm0y702qzgiLNyFRXhRQwGFTiamBnrpItlVQarqEO-b8dLrExFK2Q_LgRhgzURfNYZln3aU3eb1EhzgoJG5pxSlTnlwiNDmaQTZ13npY47RKnSo6V3_yAuhYQc8xzc6UHjd_I64Jxi8BieFL1jIiczxl7pimUz5j30hoFjPxyUsg2YlmH7Njnhg7C05QapUTlVFaTn-dN3foqybPWxxa-rwEaqrHwqOWbTLpgNfLkd8K6F3ilLZZchSrf3q_o4V_BB-pXg5D5aRXQr4ghAZBM5FPMuVKukNVu31mXcexrzuARxn9QlbEgGOurkL5Ov46QLs_8ZyY1QgjH4sgW35o3z7jG9gooPNAy_c6slrg3ZCx50XSIdZPHYN-gDtTQ2KbzIZ1reQrntt0EWguBAklJjJwg1W_jSgSqOcXJQlJAooYfGcAXzncBRvxmRCDBRiZpcDE5wHg35q0YyjN0R-aCufkYPyix5cf7dVhJRfvoTrSX7XNrjdTxkKkyvhAlGTWlX-Sofg5dgQ6-V2lTasffRWEiAKSJ9zrSOfYSNQ4eMgSHB6MNxSI2eoJLi3exqRW8tYNHKG3j4GoLyAVHgIjis5VNlRt6_XWr82PhL6KBv6dE7Pn5hK1hQmKME0k3iHKQdt0zThOB4ooQUUuY1_X3o87UMJmcLUwhBB52CZxrzXXHqW-XzBq8EKxWC7sr621wI6wZkuAngHm1eCDQr0lwsnPPoAv1o_6c5qzUpILkgrRsj5CLaDXFIAD5vUHAc6xBQRd6EG_wIHDJB0E3OdX1l3MXpCmEzuMJSs0K026KwHtkHXFD6cPlEJ6-wGkIo7rJQU31ooE_hhEZGl619xCfq7pkh-2uHW0K7z76a_ArHHqQ1pwRJVfSIDcxanOn_yfKjAfdt3zkl-QVUUWaCWSoBRJIf9aRr6Psg3cGX2Tw8o1lO4bAOa8bQBKl2ALBsi0u7zWOtD0IdWok8Geh1yT5h0DBpld2snpiKnTzHtaS9d_ehmkawDIeiAoEkH9Av3xhT9sabVAVC3MIcNd3svDTdR7ngFFZNvHID3szyEgrjwtOErREQ7XYOvQamDAIOwT6423G3Cp9hyOTh--soAfMlA0tuAWFxxZIWHQ1dt0palAuKclWqy0aI7ZDHwnt1m5no3yOzpTqGFC6HLbVAGqCCSQu2z55mnZhTys44jeFlsRRsVN31YRgiaXCO6FeMumHpHe8XjHF2RdOuwgoauyYyV5LPtBVuF3RdVeqTOR-ns936qecB6R4SQYVUvAMVPbMuyChhpPzIc4jHZ561Is_O0WlDcTe_3wsbD_uW8t9KhAnUZ3LYYyUFa0MNE3owdgr_h0uDWQRin8HuMr-9uksHxHtF_kwmJzSReOmbZpJyVpD5iF4oi3pumzojPY5nOguhgkwogpPq-0xXgGcSCBStqOEvL9sKHq0tNwA5HaoGmd-PexCXNXENUkdOIFL1av6XQZPoqHYB1VTSWodI8xWGgBim9WlswoXjZdshkTFWfuxMGej2R8_vp69dQTRTcWE8G291u94q_OKDqfXJDo7QfWCV_-eWcJriNoVP9tJx7WYnaD7Nu8l97UMtiwFxpqzUY-vnk-U9gvEZeJ65jjv_lN4rQpd1dGVUvRzRx_XrnCJENYmkbiHQGUyF_nkq8Vj2GpOCl1w8A2hxMDsW2iEr_mFNPu8U2Ir5eax_EUi46hNF2W8JntMjNC6-nVCt3gp92jY_2Cbl75CTfUJHI2bW75TtNZcNSCJIOBSHm3mC9LBN7TX36HMnwrxsiAtXwoBwu4fYJR7sx4ttmU0bX6th8TOhOI5XGBRPM1ejJZ_J4od6dlb6dcKJVlQWcU10jEpWXJ94YNMqKwzxgV53BJO_D4gmD4Xoqpv3rFbg-gGt1Pu_Mjfkp3BuX6Yjmw4vVSquSb6RToS10YNcEJlb-synVo6QkbsKqAf-Ys8ykKpcvoIWtnRszbWNA8_b0pnW2r4qxEHtudVj2AsMo92uDFhVgcWX8lebY--ICCX1aOMtI06o5aJjfD-ZpfXt8vv0tAe-AIMyrbXDHP2VgaYGaL0gDIpA0g5RI2aYO5fuBGHfZbMaZhl6YtwJhPu48CH962oB9mo0TYHo_Nkx9XDnaebQlb9bMoRPlA2T5IW3ToRb8Ds7r3KLs_FUHiL9PTsGGDZVk68m2peIsPmMr25tfw97DZzag&opi=122715837)Learn moreReplayLearn more