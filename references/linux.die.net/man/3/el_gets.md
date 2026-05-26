---
title: el_gets(3) - Linux man page
source: "https://linux.die.net/man/3/el_gets"
---

# el_gets(3) - Linux man page

## Name

**editline** , **el_init** , **el_end** , **el_reset** , **el_gets** , **el_getc** , **el_push** , **el_parse** , **el_set** , **el_get** , **el_source** , **el_resize** , **el_line** , **el_insertstr** , **el_deletestr** , **history_init** , **history_end** , **history** , **tok_init** , **tok_end** , **tok_reset** , **tok_line** , **tok_str** - line editor, history and tokenization functions

## Library

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4441459735194417105)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CwZNr2FMCatbEFNnvjeYP7YXB6AfSqLOEhwH8qvSMoxWhpvjz0B0QASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgTdAU_QAYW6jY6rT0qVcEeJQi7uXZxjy7KYFlhtXEdDzeOywlOldWDbLNysRsqTSgRieU7-eZi6eu0xNAkJXc2PnEdYVmD8YIifsGPIy7eKSA4Y1psNJjgBT_hRx30SKyOuy1X2DEp3_dyoHgzNpuek-ggdt4pdyz_RRdSQ8fgISBbSkgH0Q4yovXppTFyG6fD_6TmEK-h4MEDYk5YHd-gCypzSiC7G5tECHCCliN9wPNbXmK3eWAlQpFX2Ny1rq52Y9rWitZhZJdRRk5WkpaAKc1fJ-9FQyGfD3c35pvrvwAThi6DMywWIBYSOz9ZXoAYCgAf8y42_AqgHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYtvz-nqCylAOxCf3N-01yAqS2gAoBmAsByAsBogwDkAEBqg0CSlDIDQHqDRMI8JT_nqCylAMV2XfDBh3tQhB98A0CiA4J2BML0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADzwUASCjE4NjI3Nzk2NDIYAbIYCRICi08YAiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI1pD_nqCylAMV2XfDBh3tQhB9EAEYASAAEgIW4vD_BwE&num=1&cid=CAQS9AEABaugfWS8uGrCuqMGhoU-IGBk8edjx9xJ_58sJ-RkWWj5bW5Lc8qJo_9dJr02SsLM8HBXRQosr4RwNNRtD0G6G3Sk1ZPqT86AXBvnjoEmhX5vp0kSZdvg8gdsrYzMEmEG8q-MqzFsu10fK7t4I8DJaEvDCI3guu0kq4tyKo9wb-f1UwymycyF37DWdN9fu6KA_TWDLqNPv7ASI7HMP7mtAzgNRnQWZ6VieUEliN3ZgLRD_8flDDZS-cmGKhRQ_G4z6LiWyZxRCRQb6GoAtn1OMCvawQfYtVjD4YfJEj55MOJ7FSAs6IH7O8NcT0ioauxDJLG7GAE&sig=AOD64_25bDxa5oxe-WvqzyvPJDW3T8mRkw&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/default-no-alco/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D192091260385%26utm_campaign%3D23535535876%26utm_content%3D805209126152%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(calisthenics)_tm1(alco)_tm2(alco)%26utm_adname%3DGALnoalczvir_v2_cAF_dVE_pic_MM_tm1(alco)_tm2(alco)_len_p(google)_aY_gM_336x280%26gad_source%3D5%26gad_campaignid%3D23535535876%26gclid%3DEAIaIQobChMI1pD_nqCylAMV2XfDBh3tQhB9EAEYASAAEgIW4vD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXbDzQ6kZWQ05ZkQRLYScNmaVqaHlUJlE2pHcVztOh37sBuQ3A4lBB2q1q-ptshgxTR_ZPrb9OYz9tbX7DVPOdCyc2_NzYoqn6cZgOye7oGzAWmbPnxU2fgQzHZqRxwTU-r4u9P5bbSoTMO0gU0e6bCFO13_LqjOGqG0UPSOX3BzR83i0zxvPm2nMD19-OrCoC4ueDhYpUgK8UbjeenXwWIHSyl98Axv7G-0dbTeOGZbJIgdxTHtFu4Z540JwIU5IN4XyvWUZLbgu65tky1AUv2lgA4sBtI4IV79cv2M7J79NG4VVfrcvMMxo6FXjus8Xdrim5JAAY91_CcsEDRcXdRk2mtWRAuNuaIwsX3RDuhJQDQyXlONNce9ULR-h75Gw9-AfsxYnXIzC780cqQvtAmdn2qJm2UJGA-oauhAdWdoeGGIAOW_RceydUOh4SgVrhjP-UdOP6EG3xoDYKoSkJtf7ehk57m7JPiithQ6HYyPWLAUIC0AGNtP2I_gCN7Yw6zmtXJmsKPhr-tG6mf1ZvTkno03_geRmSsr0FDhjwhBxRi1NxElBST1v1UgvjbbXR2XDdojTkPWYxbbNUgFI0KKyQQsg9zJjCUVr-aaCt6eXlR_v9xLkUOVrOW8FsE4js1zNJaLPe6gix0FJlRJQ0PsE7h3cRQBsLP3eAnGGhpS-VkaL1NCeK_fiF-15oCGqjLglXDdFg-lt8IewEuuH1r53LCvnXWZEA6RfxmekzPKjC6_t2_jOOFCrVTePIXCbHc4XIvGfMgC0U9LR2myxjb35XfKYbHBnHvJM6v10HELf4O0gK18fejbMtZ3_QevkEUYR-DcFoig0s4Zmz7HGrW8_NEp1RvQ6_pCEZ6P26Qmaa_PKKGwVNRBs8xO-xCv67pb6d2u96ZZVlPIepkHPz_Zuf2VLOVoUgkgtTZa1ok01Iabsuns24s3t284dJMc-11tVsZo4OoMmWPI1Imo1Ley3ucJbdA582Zv9qlpNFX8MFZh41xJzySUybr58fF4pdAhLIPahqYd0vlblxpePco0NXGD47AlmDtgv1CNvwElI-OGHbN7jqcMQ5bE9YNW19GrBw4BAPtXrIdXwrWxSAftAJ5H3xnDxVgsdLmVVgxsuHVJ34mkxmkt11KrqJWY2Il1Sd0u9JNKVikvcH9cmf2V_pyfddlj6tquZmR221lpfyjDZZpPheqQqF5R5eng9cEhCNdrD3_a2F5UXjZ0YwKahL7M3jKJZBQ0Sqn0G__z7oFe46fJkGFyTV2dvk6EUCfnRtBQMLNov0k2kewCrdbE9OgVXryL4W219Q7wqBaJmm9eC2-VVwcdPig_i4trpxZuCjgI74-Bououjz9z30k0fRJ-6FYmO84pRx5jTC8P6tkmibln8POrx2q_MN_IrjNVrNAUmPs4RndsbSMcz7BVPSag4EQfAfOekpQzm0zeYimciTq11fpNApT_BYT3LNvgmuPkwBSTvtUdsUuOS7PoU8sE97ImGq7geIDMHSg192J-XshB3IxEVM3VvnRbBLaO0GQX4C9-0kbeF8wf3NkKlcFbZENz6MOJSayXMqxd0LyZyUezGsTAOwU2ts_MXU-yayO3su2DfvYd3IoA38OKO6cyJDoIvhk6M7R-WEBVeQ5Q-ak8l5NfnuLMeOoFbvfmcJKgCQqCJGwrAWteYRcpXYuJkgVh8Y6_pt-0YRpM1azNSLxkDwN5a__5dkKjL0POiHVbDVOsnZB-0QVoCm0hUzu_0JvniziSBJjTlpPTm1FQ3XU5ltGXi_oyk3U1pyjvMjZEZdyC5egsbbl-fyestYHQxZB1BN4PGmiUCJThDwEyb5aGc6kBbEVcqxN6c4XQ_arJQsw7uv_0d-GHkG69WPqP9QElX27DcnjrfiMEDkv3QfGETcImMzt2xjDCMs_6i2Ns_Zs2xTzM5JaoQ-qnrq0m2vkb3n2gemveZ8xTl2ZxqSMxmHkUBJgVWzWrreCEic_N65MPXYUFBOYanYcTXAZTHvMd3QzwamY2PVJoVZZfOetjgeSHGCvNMPvNK060cT1ailUpfCSJFMe1dN4i8sT-z2_5UdLG24-N4ZtGz0cPApfex67te0DdqY27U2PFgHgcjAdgc2_MhWhxyI59EidmlBsvijQDLTSkXf2gj5Em98s2Nwwx5S-KVG99JGlQ9wA2_AJZu3lgTECZYiUiezoUmGfy9kIMntIFP5WTl5oEMfRrPda84YypRK6vZfiTa37tzaP5-RHtWGqJyoEz3_awbGDh2sLgBXGcHgZcNBCgBPMvxTv9737GLevKZ4C_jjmzQxAKsAsBZTDssfcXjvKm-NYUNzpYnbCWAUFa6ePYXK3USAONi5ilueyyTjbeJoZOpl5BkiLaUI8uQpzqbU0id7FNF_NtMfUqvANn5jiVhURXE_Z9bUI34hkPUnq_T_pUdMq8U9w&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSiwPJnyurGwQQa2-8jqcBM_h5OYAtK_fdbBUpDgHt94nU1YDsQWEMkAzGQavENp3is-mPV_OmFN-_VJT1BiuDmNwfgcA) Command Line Editor Library (libedit, -ledit)

## Synopsis

**#include <histedit.h>**

*EditLine **  
**el_init** ( *const char *prog* , *FILE *fin* , *FILE *fout* , *FILE *ferr* );

*void*  
**el_end** ( *EditLine *e* );

*void*  
**el_reset** ( *EditLine *e* );

*const char **  
**el_gets** ( *EditLine *e* , *int *count* );

*int*  
**el_getc** ( *EditLine *e* , *char *ch* );

*void*  
**el_push** ( *EditLine *e* , *const char *str* );

*int*  
**el_parse** ( *EditLine *e* , *int argc* , *const char *argv[]* );

*int*  
**el_set** ( *EditLine *e* , *int op* , *...* );

*int*  
**el_get** ( *EditLine *e* , *int op* , *...* );

*int*  
**el_source** ( *EditLine *e* , *const char *file* );

*void*  
**el_resize** ( *EditLine *e* );

*const LineInfo **  
**el_line** ( *EditLine *e* );

*int*  
**el_insertstr** ( *EditLine *e* , *const char *str* );

*void*  
**el_deletestr** ( *EditLine *e* , *int count* );

*History **  
**history_init** ();

*void*  
**history_end** ( *History *h* );

*int*  
**history** ( *History *h* , *HistEvent *ev* , *int op* , *...* );

*Tokenizer **  
**tok_init** ( *const char *IFS* );

*void*  
**tok_end** ( *Tokenizer *t* );

*void*  
**tok_reset** ( *Tokenizer *t* );

*int*  
**tok_line** ( *Tokenizer *t* , *const LineInfo *li* , *int *argc* , *const char **argv[]* , *int *cursorc* , *int *cursoro* );

*int*  
**tok_str** ( *Tokenizer *t* , *const char *str* , *int *argc* , *const char **argv[]* );

## Description

The **editline** library provides generic line editing, history and tokenization functions, similar to those found in ***[sh](https://linux.die.net/man/1/sh)** (1)* .

These functions are available in the **libedit** library (which needs the **libcurses** library). Programs should be linked with **-ledit -lcurses** .

## Line Editing Functions

The line editing functions use a common data structure, *EditLine* , which is created by **el_init** () and freed by **el_end** ().

The following functions are available:

**el_init** ()
: Initialise the line editor, and return a data structure to be used by all other line editing functions. *prog* is the name of the invoking program, used when reading the ***[editrc](https://linux.die.net/man/5/editrc)** (5)* file to determine which settings to use. *fin* , *fout* and *ferr* are the input, output, and error streams (respectively) to use. In this documentation, references to ''the tty'' are actually to this input/output stream combination.

**el_end** ()
: Clean up and finish with *e* , assumed to have been created with **el_init** ().

**el_reset** ()
: Reset the tty and the parser. This should be called after an error which may have upset the tty's state.

**el_gets** ()
: Read a line from the tty. *count* is modified to contain the number of characters read. Returns the line read if successful, or NULL if no characters were read or if an error occurred.

**el_getc** ()
: Read a character from the tty. *ch* is modified to contain the character read. Returns the number of characters read if successful, -1 otherwise.

**el_push** ()
: Pushes *str* back onto the input stream. This is used by the macro expansion mechanism. Refer to the description of **bind -s** in ***[editrc](https://linux.die.net/man/5/editrc)** (5)* for more information.

**el_parse** ()
: Parses the *argv* array (which is *argc* elements in size) to execute builtin **editline** commands. If the command is prefixed with ''prog :'' then **el_parse** () will only execute the command if ''prog'' matches the *prog* argument supplied to **el_init** (). The return value is -1 if the command is unknown, 0 if there was no error or ''prog'' didn't match, or 1 if the command returned an error. Refer to ***[editrc](https://linux.die.net/man/5/editrc)** (5)* for more information.

**el_set** ()
: 
  Set **editline** parameters. *op* determines which parameter to set, and each operation has its own parameter list.
  
  The following values for *op* are supported, along with the required argument list:

EL_PROMPT , *char *(*f)(EditLine *)*
: Define prompt printing function as *f* , which is to return a string that contains the prompt.

EL_REFRESH
: Re-display the current line on the next terminal line.

EL_RPROMPT , *char *(*f)(EditLine *)*
: Define right side prompt printing function as *f* , which is to return a string that contains the prompt.

EL_TERMINAL , *const char *type*
: Define terminal type of the tty to be *type* , or to *TERM* if *type* is NULL .

EL_EDITOR , *const char *mode*
: Set editing mode to *mode* , which must be one of ''emacs'' or ''vi''.

EL_SIGNAL , *int flag*
: If *flag* is non-zero, **editline** will install its own signal handler for the following signals when reading command input: SIGCONT , SIGHUP , SIGINT , SIGQUIT , SIGSTOP , SIGTERM , SIGTSTP , and SIGWINCH . Otherwise, the current signal handlers will be used.

EL_BIND , *const char ** , *...* , NULL
: Perform the **bind** builtin command. Refer to ***[editrc](https://linux.die.net/man/5/editrc)** (5)* for more information.

EL_ECHOTC , *const char ** , *...* , NULL
: Perform the **echotc** builtin command. Refer to ***[editrc](https://linux.die.net/man/5/editrc)** (5)* for more information.

EL_SETTC , *const char ** , *...* , NULL
: Perform the **settc** builtin command. Refer to ***[editrc](https://linux.die.net/man/5/editrc)** (5)* for more information.

EL_SETTY , *const char ** , *...* , NULL
: Perform the **setty** builtin command. Refer to ***[editrc](https://linux.die.net/man/5/editrc)** (5)* for more information.

EL_TELLTC , *const char ** , *...* , NULL
: Perform the **telltc** builtin command. Refer to ***[editrc](https://linux.die.net/man/5/editrc)** (5)* for more information.

EL_ADDFN , *const char *name* , *const char *help* , *unsigned char (*func)(EditLine *e, int ch)*
: Add a user defined function, **func** (), referred to as *name* which is invoked when a key which is bound to *name* is entered. *help* is a description of *name* . At invocation time, *ch* is the key which caused the invocation. The return value of **func** () should be one of:

CC_NORM
: Add a normal character.

CC_NEWLINE
: End of line was entered.

CC_EOF
: EOF was entered.

CC_ARGHACK
: Expecting further command input as arguments, do nothing visually.

CC_REFRESH
: Refresh display.

CC_REFRESH_BEEP
: Refresh display, and beep.

CC_CURSOR
: Cursor moved, so update and perform CC_REFRESH .

CC_REDISPLAY
: Redisplay entire input line. This is useful if a key binding outputs extra information.

CC_ERROR
: An error occurred. Beep, and flush tty.

CC_FATAL
: Fatal error, reset tty to known state.

EL_HIST , *History *(*func)(History *, int op, ...)* , *const char *ptr*
: Defines which history function to use, which is usually **history** (). *ptr* should be the value returned by **history_init** ().

EL_EDITMODE , *int flag*
: If *flag* is non-zero, editing is enabled (the default). Note that this is only an indication, and does not affect the operation of **.** At this time, it is the caller's responsibility to check this (using **el_get** () ) to determine if editing should be enabled or not.

EL_GETCFN , *int (*f)(EditLine *, char *c)*
: Define the character reading function as *f* , which is to return the number of characters read and store them in *c* . This function is called internally by **el_gets** () and **el_getc** (). The builtin function can be set or restored with the special function name ''EL_BUILTIN_GETCFN''.

EL_CLIENTDATA , *void *data*
: Register *data* to be associated with this EditLine structure. It can be retrieved with the corresponding **el_get** () call.

EL_SETFP , *int fd, Fa FILE *fp*
: Set the current **editline** file pointer for ''input'' *fd* = 0 , ''output'' *fd* = 1 , or ''error'' *fd* = 2 from *fp* .

**el_get** ()
: 
  Get **editline** parameters. *op* determines which parameter to retrieve into *result* . Returns 0 if successful, -1 otherwise.
  
  The following values for *op* are supported, along with actual type of *result :*

EL_PROMPT , *char *(*f)(EditLine *)*
: Return a pointer to the function that displays the prompt.

EL_RPROMPT , *char *(*f)(EditLine *)*
: Return a pointer to the function that displays the rightside prompt.

EL_EDITOR , *const char **
: Return the name of the editor, which will be one of ''emacs'' or ''vi''.

EL_GETTC , *const char *name, Fa void *value*
: Return non-zero if *name* is a valid ***[termcap](https://linux.die.net/man/5/termcap)** (5)* capability and set *value* to the current value of that capability.

EL_SIGNAL , *int **
: Return non-zero if **editline** has installed private signal handlers (see **el_get** () above).

EL_EDITMODE , *int **
: Return non-zero if editing is enabled.

EL_GETCFN , *int (**f)(EditLine *, char *)*
: Return a pointer to the function that read characters, which is equal to ''EL_BUILTIN_GETCFN'' in the case of the default builtin function.

EL_CLIENTDATA , *void **data*
: Retrieve *data* previously registered with the corresponding **el_set** () call.

EL_UNBUFFERED , *int*
: Sets or clears unbuffered mode. In this mode, **el_gets** () will return immediately after processing a single character.

EL_PREP_TERM , *int*
: Sets or clears terminal editing mode.

EL_GETFP , *int fd", Fa FILE **fp*
: Return in *fp* the current **editline** file pointer for ''input'' *fd* = 0 , ''output'' *fd* = 1 , or ''error'' *fd* = 2 .

**el_source** ()
: Initialise **editline** by reading the contents of *file* . **el_parse** () is called for each line in *file* . If *file* is NULL , try *$PWD/.editrc* then *$HOME/.editrc* . Refer to ***[editrc](https://linux.die.net/man/5/editrc)** (5)* for details on the format of *file* .

**el_resize** ()
: Must be called if the terminal size changes. If EL_SIGNAL has been set with **el_set** (), then this is done automatically. Otherwise, it's the responsibility of the application to call **el_resize** () on the appropriate occasions.

**el_line** ()
: 
  Return the editing information for the current line in a *LineInfo* structure, which is defined as follows:
  
  typedef struct lineinfo {  
  const char *buffer; /* address of buffer */
  
  const char *cursor; /* address of cursor */
  
  const char *lastchar; /* address of last character */
  
  } LineInfo;
  
  *buffer* is not NUL terminated. This function may be called after **el_gets** () to obtain the *LineInfo* structure pertaining to line returned by that function, and from within user defined functions added with EL_ADDFN .

**el_insertstr** ()
: Insert *str* into the line at the cursor. Returns -1 if *str* is empty or won't fit, and 0 otherwise.

**el_deletestr** ()
: Delete *count* characters before the cursor.

## History List Functions

The history functions use a common data structure, *History* , which is created by **history_init** () and freed by **history_end** ().

The following functions are available:

**history_init** ()
: Initialise the history list, and return a data structure to be used by all other history list functions.

**history_end** ()
: Clean up and finish with *h* , assumed to have been created with **history_init** ().

**history** ()
: Perform operation *op* on the history list, with optional arguments as needed by the operation. *ev* is changed accordingly to operation. The following values for *op* are supported, along with the required argument list:

H_SETSIZE , *int size*
: Set size of history to *size* elements.

H_GETSIZE
: Get number of events currently in history.

H_END
: Cleans up and finishes with *h* , assumed to be created with **history_init** ().

H_CLEAR
: Clear the history.

H_FUNC , *void *ptr* , *history_gfun_t first* , *history_gfun_t next* , *history_gfun_t last* , *history_gfun_t prev* , *history_gfun_t curr* , *history_sfun_t set* , *history_vfun_t clear* , *history_efun_t enter* , *history_efun_t add*
: Define functions to perform various history operations. *ptr* is the argument given to a function when it's invoked.

H_FIRST
: Return the first element in the history.

H_LAST
: Return the last element in the history.

H_PREV
: Return the previous element in the history.

H_NEXT
: Return the next element in the history.

H_CURR
: Return the current element in the history.

H_SET
: Set the cursor to point to the requested element.

H_ADD , *const char *str*
: Append *str* to the current element of the history, or perform the H_ENTER operation with argument *str* if there is no current element.

H_APPEND , *const char *str*
: Append *str* to the last new element of the history.

H_ENTER , *const char *str*
: Add *str* as a new element to the history, and, if necessary, removing the oldest entry to keep the list to the created size. If H_SETUNIQUE was has been called with a non-zero arguments, the element will not be entered into the history if its contents match the ones of the current history element. If the element is entered **history** () returns 1, if it is ignored as a duplicate returns 0. Finally **history** () returns -1 if an error occurred.

H_PREV_STR , *const char *str*
: Return the closest previous event that starts with *str* .

H_NEXT_STR , *const char *str*
: Return the closest next event that starts with *str* .

H_PREV_EVENT , *int e*
: Return the previous event numbered *e* .

H_NEXT_EVENT , *int e*
: Return the next event numbered *e* .

H_LOAD , *const char *file*
: Load the history list stored in *file* .

H_SAVE , *const char *file*
: Save the history list to *file* .

H_SETUNIQUE , *int unique*
: Set flag that adjacent identical event strings should not be entered into the history.

H_GETUNIQUE
: Retrieve the current setting if adjacent identical elements should be entered into the history.

H_DEL , *int e*
: Delete the event numbered *e* . This function is only provided for ***[readline](https://linux.die.net/man/3/readline)** (3)* compatibility. The caller is responsible for free'ing the string in the returned *HistEvent* .

**history** () returns Gt]= 0 if the operation *op* succeeds. Otherwise, -1 is returned and *ev* is updated to contain more details about the error.

## Tokenization Functions

The tokenization functions use a common data structure, *Tokenizer* , which is created by **tok_init** () and freed by **tok_end** ().

The following functions are available:

**tok_init** ()
: Initialise the tokenizer, and return a data structure to be used by all other tokenizer functions. *IFS* contains the Input Field Separators, which defaults to <space> , <tab> , and <newline> if NULL .

**tok_end** ()
: Clean up and finish with *t* , assumed to have been created with **tok_init** ().

**tok_reset** ()
: Reset the tokenizer state. Use after a line has been successfully tokenized by **tok_line** () or **tok_str** () and before a new line is to be tokenized.

**tok_line** ()
: 
  Tokenize *li* , If successful, modify: *argv* to contain the words, *argc* to contain the number of words, *cursorc* (if not NULL ) to contain the index of the word containing the cursor, and *cursoro* (if not NULL ) to contain the offset within *argv[cursorc]* of the cursor.
  
  Returns 0 if successful, -1 for an internal error, 1 for an unmatched single quote, 2 for an unmatched double quote, and 3 for a backslash quoted <newline .> A positive exit code indicates that another line should be read and tokenization attempted again.

**tok_str** ()
: A simpler form of **tok_line** (; ) *str* is a NUL terminated string to tokenize.

## See Also

***[sh](https://linux.die.net/man/1/sh)** (1)* , ***[signal](https://linux.die.net/man/3/signal)** (3)* , ***termcap** (3)* , ***[editrc](https://linux.die.net/man/5/editrc)** (5)* , ***[termcap](https://linux.die.net/man/5/termcap)** (5)*

## History

The **editline** library first appeared in Bx 4.4 . CC_REDISPLAY appeared in Nx 1.3 . CC_REFRESH_BEEP , EL_EDITMODE and the readline emulation appeared in Nx 1.4 . EL_RPROMPT appeared in Nx 1.5 .

## Authors

The **editline** library was written by Christos Zoulas. Luke Mewburn wrote this manual and implemented CC_REDISPLAY , CC_REFRESH_BEEP , EL_EDITMODE , and EL_RPROMPT . Jaromir Dolecek implemented the readline emulation.

## Bugs

At this time, it is the responsibility of the caller to check the result of the EL_EDITMODE operation of **el_get** () (after an **el_source** () or **el_parse** () ) to determine if **editline** should be used for further input. I.e., EL_EDITMODE is purely an indication of the result of the most recent ***[editrc](https://linux.die.net/man/5/editrc)** (5)* **edit** command.