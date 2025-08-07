Firstly, i saw that there were four files that had the extension .z, which means that they are split zip files.
I use the command "cat quartet.z01 quartet.z02 quartet.z03 quartet.z04 > full_archive.zip" to combine them all to a zip file and then the command "unzip full_archive.zip"to exract the zip full file.
Then i got an image file, that contained string instruments.
It immediately came to my mind that i need to use the command "strings".
In order to get the flag I used "strings quartet.jpeg | grep flag"
