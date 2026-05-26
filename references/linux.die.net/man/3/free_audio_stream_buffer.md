---
title: free_audio_stream_buffer(3) - Linux man page
source: "https://linux.die.net/man/3/free_audio_stream_buffer"
---

# free_audio_stream_buffer(3) - Linux man page

## Name

free_audio_stream_buffer - Tells the audio stream player new data can be played. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void free_audio_stream_buffer(AUDIOSTREAM *stream);**

## Description

Call this function after get_audio_stream_buffer() returns a non-NULL address, to indicate that you have loaded a new block of samples to that location and the data is now ready to be played. Example:

```
mem_chunk = get_audio_stream_buffer(buffer);
if (mem_chunk != NULL) {
   /* Refill the stream buffer. */
   ...
   free_audio_stream_buffer(buffer);
}
```

## See Also

***[get_audio_stream_buffer](https://linux.die.net/man/3/get_audio_stream_buffer)** (3)* , ***[exstream](https://linux.die.net/man/3/exstream)** (3)*