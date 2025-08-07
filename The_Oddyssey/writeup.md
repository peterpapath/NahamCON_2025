I connected to the remote server with the netcat command `nc challenge.nahamcon.com 31926`.
I realized that the server just outputs from a text file and that the flag could be in there somewhere.
In order not to read the whole book, I decided to pipe the netcat command to a tee command to save the output:
`nc challenge.nahamcon.com 31926 | tee contents.txt`
Then i used grep to get the flag from inside the text.txt
