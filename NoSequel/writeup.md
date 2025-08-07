This challenge runs a web page, in which you can search inside of a database.
But, you have to use a specific format of the NoSql language.
At first, i gave a command that searches for a flag, the follows a specific regex.
Each time i made sure that the collection category was put to Flags and not Movies.
I managed to get the flag with following command:
`flag: { $regex: "^flag{4cb8649d9ecb0ec59d1.*}$" }`
The dot asterisk means that we know the first half of the flag and we want it to print if there are any files that follow this form.
By trial and error i managed to get the full flag, as i knew that the length was 32 characters.

