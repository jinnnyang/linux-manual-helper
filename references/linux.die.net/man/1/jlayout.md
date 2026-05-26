---
title: jlayout(1) - Linux man page
source: "https://linux.die.net/man/1/jlayout"
---

# jlayout(1) - Linux man page

## Name

jlayout - A Java code generator to create GUI elements

## Synopsys

```
jlayout <inputfile> [<java-source>]
```

## Description

The jlayout program reads a GUI description from the input file. The structure of the input file is explained below. The output operation is to modify a Java source code file. Regions of this file -- marked up by special comments -- are replaced by new code to create the GUI .

## Options

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-D5MxhL8eWgr7JoQn52CKy_DVqWsL2MJXRal6CIdEBxc0taEB0LYRwTU7baNyGJ5dEcuwDkItprkon7GSGpraZBmwh8oEjbv4nHxNTDRv7holg0Ps0)[![Advertisement](https://s0.2mdn.net/simgad/11588681080330171169)](https://ad.doubleclick.net/pcs/click?xai=AKAOjstDIudsTkQeAixiCEAXD_KibTTVglanRSHa9shNuCmrFT_CGNIBh1oefvgHMIfS4pO8E6WJusXiaUEvz1mp8_Z_KsCwDZP7hXoeWlXQQceRP_f6kwBUcfH-d_br-fuDltGjB2SF7J_iQLfZ1yZ_iIyptTuQ9H68c3OTv4E5VW3ISKkCpkzKqVxR6ZBydcJ9p46_v8nnKSyw3PDvO_ZEXYOYOyGXlF86ZA9roMAu3ik-DzLeVKgQ2qxj5rGV-R-EoMbW4kX90J4Ntu5SNpyh4oVHuEcM4_Tu3Bp6AR1m2G811hs7caV_eMdr5CSGBpxgLg43XXd33mLzumeWiiXk0J9J4G4IFaRa5lIMdrAYnfhlHMFcsNfWEKitv3aXboHeuw8XLcwdjmdqWBfwLa0jyTP83TWvMgqp7ZJ2W37wB2__n3p9FEMnHUs3SiAH9852w-XBYuljZXzsaHIfcDD94T6iVEu10RQm0x3eEOK2g1XdAFAPhFo0C2n7G-9oRq8aMaoUjKaWmt6HxPLh2BSMsPbzES-Se2ap27d1pvMos1X4XCU6czqSL_Xb9z8Ij0o5ZKpeK0jP2ZAQEzOwxnmULEaBxcCjg1OyCCtwjdC5HjjH19iPAXnHsgcP0ucNLrvQl50CgS00UHCkAvJxpISeL2NyIzevLPMUhQAM_AnQsXOKSEFTa7SxdagQVXa7UitqR0Vw0e1XM_WwucHr08GHDTxMdqST9o5gPHEU4YWxZrA9qta5jlxsNExNATl4WTwGvsjSMb10AYs1F4PYN5wCL5mFhPfC72rI6JClE4xNUEwFDqGpWzzpLPmG463JUQ9mNFIKKrkJt__nMW03pvscOqbaeccYh4z3qt1PTLkMBVTYtHtzYA8dtnKwiaSesP-_6hZ9oHNpipZlMZ63qoMrFdZkgkrFyfHjYe1-jQY2-EveMd7PMWANFgySD-epCfqD92T_kRkX_gOuhS8-yDKonjQ4VZlj7oOxMD17BQEuLiiOnvsj7ei4jgZAPYCsiFhW84YhQC12XY86xeuSpGmXXHleZxf4LHbeSHrru-RkFFssSxJtsoSJnNhg1-JtKbrkg60sEu2UkZJPESl4f7kI8XE7Ie6E2lSKZLloMLNOlBpBdywapsiKWJaAZ9QF_dkshyLLczEaZAC2l0suoPAFDN12qWWEDdDS3_O_PvLPqyeqMr7YZ2LpZc3rnqWU4LUHw9sIvZRp2zVfLyGj6thYEzAVhLNhbti5PnwaE-G-CjDmYvzRhhJX3JFfwTZ3W-AxwUekuMzVnzpffl6lEvE3synqmJjhJi95tiD8Sw4fy8eVQxh5BPmleBUBEtU8rbF5LjgbyKQPxUbKbFErVQ0epTVXfGVWCY9QpV0Cyyb3v3jl8wRKoT5bP-dnZ3PgATFVgd-wF_KI8ZJT6PriCxehjZ-Ev99ebSZHUChtBM5OOaTlfV4oRmmk1pXhquUZ4eLuSbS5RpOkNnvBfr2AzXTT5Ovb8Pm8ghOBJGsh60x1HFL4sWRVzUCvu2M7_PxepjpUj1b1z-s4wWLIw3APRssg4_Rq3z_IwHRClQbP5th8ddvKqwhfEVSwrWbkvhP3jPVPWsaLtIS5vdftJeQaYQqQ55Bsggsr707QuU057r3CBn7XAaZhFHYgtjQcgyF5ZVwsjGqSAN6XBuXHEK1_CsLMXTjI9CdPCXRF45jWoSsobk8tJhGDBRRQ70Q2vZ77ICLuM6mhSQfgGdM&sai=AMfl-YSGtbG8qWJ3fRnLi_Ds6JZ7HDErpsqXK63d3WPxheJMxRgNrJS6hKz5YrvQaPt4Y67LmGsjhkcvB1edIkM40gMdHHervZVnNzIJ9fWbg1BVy6UOKBJuVLkH4x0V5DwZ3AFyHr4ethkdMDp5-n8V1KllmLW-_spsy3tmDjewNbZBHATpmE9qIFPHLKoU3a8iVE3qRGGvwOPqpG7Z-QJN-zLY4MLEBhpVq6PBbh3hXcOnprUSwZEivfQmPAzocrh4uB8Pi4H6LjdiN8zz8WVfQKhV_iVPPvGUU5iWoC86l6JWf_Ez2BEaJ4i8TIyAiCas9EHOMcez0U4NGrb42rkAdnloo0GOXoHes07bYlfpxGAKl5fO1nhN0QdY8j1eCDlHCMwFp98ONyE9lI_Qxmj-A4CY7eKKp9FlotCI1MTYpWZlKjhwmpQDq62LwSUX45l4EBxCw0Ky3AmTlOHGyCtYSpmteG-WmDU_EluJ2eCkF-vF5ZFgWmKQI0dLpEpqyobY8IUpsFN2AbcJ3sF3zaImEjmuIY_zx7ohcmyHFY73g58FEl2Rm7tkKaHjucgX9jRZPetJ2XCQTV9SSpt8BqiJvqPOb9pN141qPwNMa8APMxkxLNnnJ1R8YMVN8085dwMkxCZ9XNWFl0izhUk5sFsxbIgjJqcN6xCgbag-S_lrBkizWen5n5L-BEVhBtsv2jBkBLsFc-z-Vq5S6ivZCoKlXN07wT3SxAK49EYZP7HOL0IJ-QxV9FvZAIIW0YJ0GThAU_v_DaVPnslaYzCoUlJVXN0aoMpC7RPFvlGHE8s-vzDB-2OvFZyvJDsLhOv-7oigyclsWCWg4xbUhQ&sig=Cg0ArKJSzB-au3tc8UqV&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUtM0jrTlqsjr2GiKFH1IV6IAcUHpbuguaYZv3JP8hPxSNgqTwOnR8n9Isd9zWvHVMMF-EJrMir2rulRecXEkUqFyCl8kt7k1MqoWksLB5-VFYWDZNmJ13yAm5zvf-6kS3RnYqtg1lr8Eh-zYJeLh-I0hh6cl37jLsWrei3pYluLKB6wu4DVTdDCEI9oyNkU_igK8IqdIpTuoLOhvlSzy-0uiNzCP0kuO_9TTaDPqiVMbPMjwHOc9qZ1rpKWonSAIlclkivk3oA9icFVWUakwutrL6LLmLj0OlB2WtswmzEpPprTkE7DfXhV1f6UjKgJov2MBHjWr0QvOT6UWY6DMOyukadXJlbqEJ8J1VAPIubHuo5txUq_6fR6BZfeNbh5HpqYKHOEltbHYZKfxBlU49BSOMwIMPch_RtIii4UYy0Gj-sj-mcS3nGBs8Z3uJHRcuP9z8EEL1clwlp2ozX1_aCcJK_ttvnSrrhXxhlRrob5M9YVkJ5lM3rpx4nVQcj2fIFV1uvOvsr3_rC6BasaxSVuSR9ntUwAhVu2qsmBj67O1yDlolU4F_UsF8dk_KyAohH7eMKzpaUT0gYQgKNEEl5e2plsyAHcUAeRn7TI-VAKh2LoenTcCbuP-uKXmmgPFvg5nE7pvy-gmYqinO8ClIQTvU016qAXx1Tm2kaA8ZQkBU4_xtiTflSC6kOpkX4q8fI57i7bL3l-JjeQEDi--52YNa6FIq9dTC7UgCkhpb4muslhzzzjWS7nQx0FL6fjly0v7Y4mWDWV0IqXXk_TYAsZyp0LCUgEw-qQRUv1SvYuwlC7VJ_pmUlCi7lWzDtYU4D8_La7ooP_fpsm87ymWbevf_42GHl4sI5qZokpAgDW_eNWrOo3mi99bfX_zqt0ZN4eQptrOt-u6UCAhMP2fz9KfXf-jv7UzQ9BG-6sphGK9HNiJYL3FyFgb-z2Iz20uJ1mZXK-ViRL_H681vDRUMs1ltLVXe1NvH5PErDet7dlmg4hQGbHqOLhoPl8SHvfbkktBymd2jw-8JAIC0Ygvxk_XJS4mRblBr8437cYAbQkga1em34lHPBodB6BRutO1epHVpwNJ0KCcP5ODjbnDUklClx43BlyDnQSXbuIQdms_SfqwArgpmIq_eQSxJnhAevNfWcOtuXIQH5r-SDfFhCXFNxmapxdqiMuDw5zjekWfUEgrKMp5lAq7w4ZYaOXpggM25uhOQWX2H_sBPx-VegkzLMSl1yenJ0kanmxEGfw43s9bjQpLkVuOMe19OX4UjUuvWc4HS3xIQuS_f1e2gg3KlgJGZzEGr27KwPogfUnuv9cLyiecNUSnma-jNU1SuGehxRHYTMeJDir9tslc-V_QV0CR5qR3RMWX4BQz-UdSDlcWI8Dg_sjWrqD-yj3acZHL4Tui12WjEShT2OXb6HW5HBOWeqiVZGgqgXpDwG78CXegyQ5O76MTbwEOflw5C121wThqap4ljBH2p0bk_LlhGD-BkANRfD_pO1BNdtxMahYSZwQSL0lfRYx7CCa_PIDrf8A26BQ3SjwjEiXGBfEyaAMG1JoGl-ltLm4F65OsrhZ1qqV_6rYybl0Q-A37vVvyOQOiCbhF1mBp-O33tDmWecqzyHAsaTsvMoYnX8g3SUWum5gZ8y3DfQog05DbCGmEZ_ftk4ehfx1632BBornFzOYAJe1Ru1vat1NUWQlHRBlHCJWuKP5wOihxomjPG5rv-aza68DcPvtm41voc0uyu2sUrJejqYvrwKnysim_OIuoInLuzWPxAU5qf9uOAIBBv3Jh2RvlTnujCChgSBGRQ8Gc8qDoNdiWYVQJhLFRaP8J3FsId8rG8tHWLeeAk3Ug-ukQOGEuEroZxt-JquVe0D04k0nc-LC8NAuFFd6bPmrJAnLTnEkNS31KSt85al-fkNXwkE1XXDNDLc9odPeuPb4hQr9Pnv44OKafdLv0ogbd-wq3tsHqcrA_IZypRU1slL11MuInc060eGxaqvHXYL1fXcK1zHmBhK2Nl9wgW-XRtHWjccZM-tYTCb4TARPry68kOBw5MQa7QVlsDAuVD780Q06AyfcOCOnNUQ5CbZ1v0obOqlL19Xp7r9TeW-U1E9tbrm_wB4cIRFSYFJFPpkjsJ4u1kgfaxWXdydckMP77P8LLh1m_GXiuUmoNr7fvCQ3qRU1pH048lJJWrqwnVMsblwd0XiMwaFCD7H8T4ltAK2MZV_nT2a_4A7xXnqa6NcutuNQWKk9e-zGmbRNpHCW3ngZGnvXSKMydf5544-9nt1JYPSTBI6I21nEKyCe2y-CUqIiTWLc1-Fj4IJlhruxs__fmRMPxzA991CAWDxguMM_cpHgtpz_mRc-eNwsEdG1b6B5AHEqkTDAMLiSQxYgUgv5CodHNUjj7V1OzlHntMvvX48cr6TvEDGSZvXKD0INA7ht9FSNg)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTte49CCBN2jSs0Mjiq28JnbZ2L5ERYbcTr-LDRAQxwSuOvYgNrOrN1A6kWc6aCDkAa71u5PjZOB8nrUqLF_ewdXtLXrA)

**-h**

issues a help text.

**-v**

prints version information.

## Return Value

The program returns 0 on success, a positive value on exit.

## Errors

There are two classes of errors: Syntax errors in the input file and processing errors while the program is running (i.e. not enought memory...)

Whenever applicable jlayout includes file name and line number of the object to which the error is related.

## Diagnostics

Errors are reported to standard output or standard error output depending on the dklibs preferences set for logging.

## Files

**Input file**

*General input file structure*

The input file consists of a list of sections. Each section describes one GUI object. All sections -- except the first section -- are started by a section header. The section header contains the GUI objects class and variable name in square brackets. The first section is for the object class defined in the Java source code file, so it does not need a section header.

The remainder is a list of key/value pairs to set object attributes. Key and value are separated by ''=''.

In addition to normal lines there are control lines. Control lines are started by a dot. The can be used to set options for the jlayout program or to establish default values for some attributes.

*Control lines*

Option lines
**.option use tool tip text as accessible description** = *boolean*
: For objects with no accessible description set we can choose whether or not to use the tool tip text as accessible description.

Default lines
**.default fill** = *fill*
: This is the default fill style used when no fill style is attached to an object. For fill styles see ''fill'' below.

**.default border** = *border*
: This is the default for the space between objects in a container if not border attribute is attached to the container. For more information see ''border'' below.

**.default anchor** = *anchor*
: This is the default anchor if no anchor attribute is attached to an object. For details see ''anchor'' below.

*attributes*
**enabled** = *boolean*
: enables or disables an object.

**layout** = *layout*
: 
  chooses a layout manager for the current object. Use one of the following: ''GridBag'', ''Card'', ''Border'', ''Box.X_AXIS'', ''Box.Y_AXIS'', ''Box.PAGE_AXIS'', ''Box.LINE_AXIS'', ''Flow'' or ''Grid''.
  
  SpringLayout and GroupLayout can not be used.

**border** = *border*
: 
  specifies the space between objects in a container.
  
  NOTE: This is not the space around the current component but the space between contents objects in the current object (the current object is a container).
  
  The *border* must be a Java-int-expression.

**use content pane** = *boolean*
: specifies whether to add contents objects directly to the current object ( *false* ) or to the content pane returned by *getContentPane()* ( *true* ).

**contents** = *object and placement*
: adds a contents object to the current object (the current object is a container). Some layout managers require placement information after the object name. Placement information format depends on the layout manager used by the current object:
: 
  GridBag
  
  start column, start row, width, height, anchor and fill. Anchor and fill information is optional, see below for an explaination. Start column and row can be specified directly (numeric values) or relative to the previous object:
: 
  **.**
  
  Use the same column/row number as for the previous object.
  
  **+** *n*
  
  From the start position of the previous object move *n* columns to the right / rows downwards.
  
  **-** *n*
  
  From the start position of the previous object move *n* columns to the left / rows upwards.
  
  Card
  
  A Java-String-expression returning a string which
: can be used to activate a card. If the placement information is ommited, jlayout creates a string from the number of the current object.
: 
  Border
  
  One of the anchors: '' PAGE_START '', '' LINE_START '', '' CENTER '', '' LINE_END '' or '' PAGE_END ''.
: Box..., Flow and Grid
: No placement information is necessary. Objects are added to the container in order of appearance in the input file.
: For Box... and Flow one can add the special object **$glue** to add horizontal or vertical glue (depending on the direction of the BoxLayout.

**fill** = *fill*
: specifies how an object can grow if there is more room available than needed. Use ''none'', ''horizontal'', ''vertical'' or ''both'' for ''The object is not allowed to grow.'', ''The object is allowed to grow horizontally.'', ''...vertically.'' or ''... in both directions.''.

**anchor** = *anchor*
: specifies where to place in object if there is more room available than used by the object. Use one of the following directions: '' NORTH '', '' NORTHWEST '', '' WEST '', '' SOUTHWEST '', '' SOUTH '', '' SOUTHEAST '', '' EAST '', '' NORTHEAST '' or '' CENTER ''.

**text** = *text*
: specifies the text for all GUI elements showing text (i.e. labels, buttons...).

**icon file name** = *name*
: specifies the file name of an icon to show.

**tool tip text** = *text*
: specifies the tool tip text.

**accessible description** = *text*
: specifies the text for the accessible description.

**title** = *text*
: specifies the title for the JFrame, JDialog or JApplet).

**constructor** = ***arg** (s)*
: specifies the function arguments passed to the objects constructor. For some objects jlayout automatically chooses one of the appropriate attributes as constructor if the constructor attribute is not specified.

**width** = *width*
: specifies the width of a text field in characters.

**horizontal alignment** = *alignment*
: specifies the horizontal text alignment, one of: ''leading'', ''left'', ''center'', ''right'' or ''trailing''.

**vertical alignment** = *alignment*
: specifies the vertical text alignment, on of: ''top'', ''center'' or ''bottom''.

**size group** = *identifier*
: specifies the name of a size group. Specify the same name here for all objects which must have the same size.

**button group** = *identifier*
: specifies the ButtonGroup for radio buttons.

**component border** = *border*
: specifies how to render the border of a component:
: 
  empty
  
  Draw an empty border.
: etched *subtype*
: Draw an etched border, either ''lowered'' or ''raised''.
: bevel *subtype*
: Draw a bevel border, either ''lowered'' or ''raised''.
: 
  line
  
  Draw a line.
: matte *matte-type*
: Draw either a solid color (''color: *color* '') or a tile pattern using an icon (''icon: *filename* '').
: titled *text*
: Draw a border and place a text label.

**minimum size** = *w h*
: specifies the minimum size (numeric values).

**preferred size** = *w h*
: specifies the preferred size (numeric values)

**maximum size** = *w h*
: specifies the maximum size (numeric values).

**action command** = *text*
: specifies the additional information text for the action event.

**action listener** = *listener*
: 
  **item listener** = *listener*
  
  **window listener** = *listener*
  
  **caret listener** = *listener*
  
  **change listener** = *listener*
  
  **component listener** = *listener*
  
  **container listener** = *listener*
  
  **document listener** = *listener*
  
  **focus listener** = *listener*
  
  **internal frame listener** = *listener*
  
  **key listener** = *listener*
  
  **list data listener** = *listener*
  
  **list selection listener** = *listener*
  
  **mouse listener** = *listener*
  
  **mouse motion listener** = *listener*
  
  **mouse wheel listener** = *listener*
  
  **property change listener** = *listener*
  
  **table model listener** = *listener*
  
  **tree expansion listener** = *listener*
  
  **tree model listener** = *listener*
  
  **tree selection listener** = *listener*
  
  **tree will expand listener** = *listener*
  
  **undoable edit listener** = *listener*
  
  specify event listeners for various event types. Use a variable name for a variable containg an object which already exists.
  
  This name is used twice, once in *jLayoutSetup()* and once in *jLayoutCleanup()* .

**transfer handler** = *handler*
: specifies the transfer handler.

**default close operation** = *operation*
: specifies how to hande a window closing event. Use one of ''nothing'', ''hide'', ''dispose'' or ''exit''.

**contents border** = *border*
: specifies the space between objects in sub-containers of the current container.

**contents fill** = *fill*
: specifies how to fill objects in sub-containers of the current container.

**contents anchor** = *anchor*
: specifies the anchor position for objets in sub-containers of the current container.

**Java source file**

The Java source code file must contain special comments to mark the regions to be replaced by jlayout.
Variables
: Use // jlayout.variables.begin ... // jlayout.variables.end to mark the region for variables.

Setup function
: Use // jlayout.setup.begin ... // jlayout.setup.end to mark the region for the *jLayoutSetup()* function.

Cleanup function
: Use // jlayout.cleanup.begin ... // jlayout.cleanup.end to mark the region for the *jLayoutCleanup()* function.

## Examples

**Input file example inputjl**

```
.default border =     2
.default fill =       none
.default anchor =     west

border =                      2
fill =                        none
title =                       "jlayout"
layout =                      border
menu bar =                    mb
default close operation =     dispose
contents =                    pa      center

[JPanel pa]
component border =    titled  "Panel"
layout =              gridbag
contents =            la1     0 0 1 1 west
contents =            cb1     1 0 1 1 west
contents =            paBu    0 1 2 1 center

[JLabel la1]
text =                "Label"

[JCheckBox cb1]
text =                "Checkbox"

[JPanel paBu]
layout =              box.line_axis
contents =            bu1
contents =            bu2

[JButton bu1]
text =                "Button 1"
action listener =     this
tool tip text =       "Exit this application"
size group =          sg1

[JButton bu2]
text =                "Button 2"
action listener =     this
tool tip text =       "Exit this application"
size group =          sg1

[JMenuBar mb]
contents =            mMenu

[JMenu mMenu]
text =                "Menu"
contents =            miItem

[JMenuItem miItem]
text =                "Item"
action listener =     this
tool tip text =       "Exit this application"
```

**Java source code file example LogoWindowMain.java**

```
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import java.awt.event.WindowEvent;
import java.awt.Container;
import java.awt.BorderLayout;
import java.awt.GridBagLayout;
import java.awt.GridBagConstraints;
import java.awt.Color;
import java.awt.Dimension;
import javax.swing.WindowConstants;

import javax.swing.BorderFactory;
import javax.swing.Box;
import javax.swing.BoxLayout;
import javax.swing.ImageIcon;
import javax.swing.JPanel;
import javax.swing.JMenu;
import javax.swing.JMenuBar;
import javax.swing.JMenuItem;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JButton;
import javax.swing.JCheckBox;

public class LogoMainWindow extends JFrame
  implements ActionListener
{

// jlayout.variables.begin
// jlayout.variables.end

// jlayout.setup.begin
// jlayout.setup.end

// jlayout.cleanup.begin
// jlayout.cleanup.end

  public LogoMainWindow()
  {
    super("");
    jLayoutSetup();
  }

  public void actionPerformed(ActionEvent e)
  {
    WindowEvent we = new WindowEvent(
      this, WindowEvent.WINDOW_CLOSING
    );
    processWindowEvent(we);
  }
}
```

**How to run jlayout**

```
jlayout input.jl MyFrame.java
```

## Environment

There are no special environment for jlayout. Like other dklibs-based applications jlayout uses the LANG environment variable to find the language for log messages.

## Restrictions

The SpringLayout and GroupLayout layout managers are not supported.

## See Also

[http://dktools.sourceforge.net/jlayout.html](http://dktools.sourceforge.net/jlayout.html)

## Author

Dirk Krause

## Copyright And License

Copyright © - 2008, Dirk Krause All rights resrved.

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

```
* Redistributions of source code must retain the above
  copyright notice, this list of conditions and the
  following disclaimer.

* Redistributions in binary form must reproduce the above
  copyright notice, this list of conditions and the following
  disclaimer in the documentation and/or other materials
  provided with the distribution.

* Neither the name of the Dirk Krause nor the names of
  contributors may be used to endorse or promote products
  derived from this software without specific prior written
  permission.
```

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS " AS IS " AND ANY EXPRESS OR IMPLIED WARRANTIES , INCLUDING , BUT NOT LIMITED TO , THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED . IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT , INDIRECT , INCIDENTAL , SPECIAL , EXEMPLARY , OR CONSEQUENTIAL DAMAGES ( INCLUDING , BUT NOT LIMITED TO , PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES ; LOSS OF USE , DATA , OR PROFITS ; OR BUSINESS INTERRUPTION ) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY , WHETHER IN CONTRACT , STRICT LIABILITY , OR TORT ( INCLUDING NEGLIGENCE OR OTHERWISE ) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE , EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE .