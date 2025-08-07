Firstly, i got to the web server and i realized that it needs authentication so that i can get the flag
But the authentication method was exposed through the js file
For the username it uses Rot16 cipher and transforms the word "dqxqcius" to "nahamsec"
The password uses Vigenere Cipher and transforms the word "YeaTtgUnzezBqiwa2025" with the key "nahamcon" to "LetTheGamesBegin2025"
I use the right credentials to connect and get the flag
