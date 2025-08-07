This challenge provides us with a source file, which hash the format of data.
At first, I couldn't find anything with strings, but then I realized that there might be steganography.
I used the command `binwalk -e challenge.martian` to extract the hidden files.
With the help of the tool called `exiftool` i managed to identify the 34 file as an img type file.
I opened it and I got the flag.
