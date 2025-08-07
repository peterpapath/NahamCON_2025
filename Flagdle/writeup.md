The challenge is built like the famous game Wordle.
Each time I write a flag through the request, i get different colors on each letter space.
Grey means the character does not exist in the correct answer, yellow means the character exists but its not in the right space and green means that the character exists and it is in the correct space.
From the CTF rules we see that the flag follows a specific format: flag\{[0–9a-f]{32}\}
So we are looking for the characters from 0 all the way to e
Each time to check we send the folloing request:

```
The full POST Request:

POST /guess HTTP/1.1
Host: challenge.nahamcon.com:31009
Accept-Language: en-US,en;q=0.9
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7, application/json
Content-Type: application/json
Accept-Encoding: gzip, deflate, br
Connection: keep-alive
Content-Length: 55

{
"guess": "flag{bec42475a614b9c9ba80d0eb7ed258c5}"
}

```


I decided to brute-force this challenge by giving full flags each time, but I went slow.
I tested which character belongs to each space once at a time, until I got a full flag.
Then I tested the whole flag and it was correct.
