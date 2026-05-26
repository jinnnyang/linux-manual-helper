---
title: cboard(6) - Linux man page
source: "https://linux.die.net/man/6/cboard"
---

# cboard(6) - Linux man page

## Name

**cboard** - an ncurses PGN browser, editor and chess engine frontend

## Synopsis

**cboard** [ **-hvC** ] [ **-E -t -V -S -R** ] [ **-p** *pgnfile* ]

: 
  ## Description

**cboard** is an ncurses PGN browser, editor and frontend to various chess engines supporting the XBoard protocol.

The following command line options are available:

```
-p   pgnfile
```

Load a PGN formatted file. If the filename extension ends with .Z, .bz2, .gz or .zip, then it will be uncompressed (and compressed if saving) automatically provided you have **[compress](https://linux.die.net/man/1/compress)** (1), **[bzip2](https://linux.die.net/man/1/bzip2)** (1), **[gzip](https://linux.die.net/man/1/gzip)** (1) and **[zip](https://linux.die.net/man/1/zip)** (1) installed.

**-E**  
Stop processing a file when a parse error occurs. Overrides configuration parameter.

**-V**  
Validate the specified file only. If a parse error occurs **cboard** will return a nonzero exit status.

**-S**  
Validate the specified file and output the PGN formatted game to stdout. If a parse error occurs **cboard** will return a nonzero exit status.

**-R**  
Like **-S** but output a reduced PGN formatted game which includes only the seven tag roster and move text without any annotations.

**-t**  
Normally when **-S** is specified custom tags aren't written. This option enables custom tags in *~/.cboard/config* to be added to the output.

**-C**  
Enable strict castling. Useful when only validating a file. This option overrides the config value.

**-v**  
Version information.

**-h**  
Program help text.

## Configuration File

Empty lines and lines beginning with a '#' are ignored. Other lines are parameter and value pairs which must be on the same line and separated with one or more space or TAB characters. Options which are noted to accept a value of *BOOL* can be one of: *true* , *1* , *on* , *yes* OR *false* , *0* , *off* , *no* .

```
engine_cmd   command  [args ...]
```

: 
  The chess engine command to execute with any arguments. The default is " *gnuchess --xboard* ". Others haven't been tested but any engine that supports the XBoard protocol should work.
  
  **engine_protocol** *protocol*  
  The version of the XBoard protocol to use. At the moment all this means is whether to send SAN formatted moves (protocol version *2* ) or regular FRFR formatted moves. The default is *1* .
  
  **engine_init** *command*  
  A command to send to the chess engine each time a new game or round is started or reset. Can be specified more than once.
  
  **bind** *mode key command* [description]  
  This allows you to change the default key bindings for each game mode. Each game *mode* has it's own set of commands *command* with an optional *description* which is shown in the help text. See *config.example* included in the archive for available game modes and commands.
  
  **cbind** *type key command*  
  Bind the specified *key* to the engine command *command* . The bound key will only be available in play mode and will only be sent to the engine if it doesn't conflict with other play mode keys. The *type* argument specifies how a repeat count is treated. When *set* , typing a number then pressing the bound *key* will append that number to *command* . When *repeat* , typing a number then pressing *key* will send *command* the repeat amount of times. If *none* , then *command* will be sent without modification.
  
  **macro** *mode key key_sequence*  
  A *macro* is like pressing a series of keys automatically without interaction. The specified *key* "presses" the keys specified in *key_sequence* when in *mode* . The *mode* may be *play* , *history* , *edit* or *any* . When *any* , global keys may be accessed.
  
  **jump_count** *integer*  
  When viewing move history, you can jump more than one move to the next or previous move with the UP and DOWN keys. This sets the number of moves to jump. The default is *5* .
  
  **tag** *name* [ *value* ]  
  Custom PGN tags to add to new games. This can also be used to overwrite default tag values. It can also be used more than once.
  
  **line_graphics** *BOOL*  
  Enable or disable board line graphics. The default is *off* .
  
  **board_details** *BOOL*  
  When enabled castling availability and the en passasnt square will be shown on the board. This can be toggled with the 'd' key.
  
  **save_directory** *path*  
  If set, the default directory where games will be saved and restored from. A tilde '~' will be expanded to your home directory.
  
  **mpl** *integer*  
  The maximum number of full moves to write per line when saving. If *0* then write the maximum number of moves that will fit in 80 columns.
  
  **save_prompt** *BOOL*  
  When saving a game, prompt to edit PGN tag data. Or when saving in history mode, prompt for additional save commands. The default is *on* .
  
  **delete_prompt** *BOOL*  
  Prompt before deleting games with the "D" command. The default is *on* .
  
  **stop_on_error** *BOOL*  
  Stop processing a file when a parsing error occurs. Normally a game or round will be flagged and the rest of the file will still be parsed.
  
  **valid_moves** *BOOL*  
  When a piece is selected, show valid squares the piece can move to. The **color_board_white_moves** and **color_board_black_moves** color parameters can specify alternate colors for the valid move squares. The default is *on* .
  
  **strict_castling** *BOOL*  
  When enabled a castling move will be invalid if the opponent can attack a castling square, beit the King, Rook or the squares between the two. The default is *off* .
  
  **pattern** *filter*  
  When in the file browser you can filter what is displayed with a **[glob](https://linux.die.net/man/7/glob)** (7) pattern. Directories, including hidden directories, are always displayed reguardless of the pattern. The default is '*.[Pp][Gg][Nn]*'.
  
  ## Colors

```
color_board_window   foreground background  [ cattr  [ attr ]]
```

: 
  **color_board_selected** *foreground background* [ *cattr* [ *attr* ]] **  
  color_board_cursor** *foreground background* [ *cattr* [ *attr* ]] **  
  color_board_black** *foreground background* [ *cattr* [ *attr* ]] **  
  color_board_white** *foreground background* [ *cattr* [ *attr* ]] **  
  color_board_graphics** *foreground background* [ *cattr* [ *attr* ]] **  
  color_board_coords** *foreground background* [ *cattr* [ *attr* ]] **  
  color_board_white_moves** *foreground background* [ *cattr* [ *attr* ]] **  
  color_board_black_moves** *foreground background* [ *cattr* [ *attr* ]] **  
  color_status_window** *foreground background* [ *cattr* [ *attr* ]] **  
  color_status_title** *foreground background* [ *cattr* [ *attr* ]] **  
  color_status_border** *foreground background* [ *cattr* [ *attr* ]] **  
  color_status_notify** *foreground background* [ *cattr* [ *attr* ]] **  
  color_status_engine** *foreground background* [ *cattr* [ *attr* ]] **  
  color_tag_window** *foreground background* [ *cattr* [ *attr* ]] **  
  color_tag_title** *foreground background* [ *cattr* [ *attr* ]] **  
  color_tag_border** *foreground background* [ *cattr* [ *attr* ]] **  
  color_history_window** *foreground background* [ *cattr* [ *attr* ]] **  
  color_history_title** *foreground background* [ *cattr* [ *attr* ]] **  
  color_history_border** *foreground background* [ *cattr* [ *attr* ]] **  
  color_message_window** *foreground background* [ *cattr* [ *attr* ]] **  
  color_message_title** *foreground background* [ *cattr* [ *attr* ]] **  
  color_message_border** *foreground background* [ *cattr* [ *attr* ]] **  
  color_message_prompt** *foreground background* [ *cattr* [ *attr* ]] **  
  color_input_window** *foreground background* [ *cattr* [ *attr* ]] **  
  color_input_title** *foreground background* [ *cattr* [ *attr* ]] **  
  color_input_border** *foreground background* [ *cattr* [ *attr* ]] **  
  color_input_prompt** *foreground background* [ *cattr* [ *attr* ]] **  
  color_menu** *foreground background* [ *cattr* [ *attr* ]] **  
  color_menu_selected** *foreground background* [ *cattr* [ *attr* ]] **  
  color_menu_highlight** *foreground background* [ *cattr* [ *attr* ]] **  
  color_menu_graphics** *foreground background* [ *cattr* [ *attr* ]]
  
  Color and attributes can be modified from the configuration file. There are up to four values for each parameter. The first two are the foreground and background colors which must be one of: *black* , *white* , *blue* , *green* , *yellow* , *cyan* , *magenta* or *red* .
  
  The third and fourth values are optional and set terminal attributes. The third sets attributes for color terminals and the fourth for non-color terminals. Multiple attributes may be assigned by separating them with a comma. Note that not all terminals support all attributes. The following attributes are recognized: *bold* , *reverse* , *dim* , *standout* , *underline* , *blink* , *invisible* and *none* .
  
  Some color parameters have a _window extension. This will set the default color and attibutes for all characters for the given parameter set.
  
  ## Return Value

**cboard** will return 0 on success or 1 on failure. Failures are file access errors, parsing errors or command line usage errors.

## Files

```
~/.cboard/config'                    Configuration file.
```

~/.cboard/cc.data  
Country codes. Used when editing the "Site" tag.  
~/.cboard/nag.data  
Appending to this file is fine for custom NAG types, but lines before 140 are reserved by the PGN standard.

## See Also

**gnuchess** (6), **[ncurses](https://linux.die.net/man/3/ncurses)** (3), **[glob](https://linux.die.net/man/3/glob)** (3), **[glob](https://linux.die.net/man/7/glob)** (7), **[regex](https://linux.die.net/man/7/regex)** (7)

## Authors

Ben Kibbey <[bjk@luxsci.net](mailto:bjk@luxsci.net)>

BSD January 09, 2003 BSD