I went to the web server and I open the js file. I immediately realized that I have to place the right color hue at the right spot
In the file it uses a function that sends the solution to an api server and checks the results.
After I examined the coordinates and the colors, I created a POST Request payload to send to the api/verify-ctf-solution. I also added the Content-type and Accept headers, so that it accepts the format type I send

```
Full Request:

POST /api/verify-ctf-solution HTTP/1.1
Host: challenge.nahamcon.com:32528
Accept-Language: en-US,en;q=0.9
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7, application/json
Accept-Encoding: gzip, deflate, br
Connection: keep-alive
Content-Length: 347
Content-Type: application/json

{
  "particleData": [
    { "x": 367, "y": 238, "colorHue": 0 },
    { "x": 412, "y": 293, "colorHue": 40 },
    { "x": 291, "y": 314, "colorHue": 60 },
    { "x": 392, "y": 362, "colorHue": 120 },
    { "x": 454, "y": 319, "colorHue": 240 },
    { "x": 349, "y": 252, "colorHue": 280 },
    { "x": 433, "y": 301, "colorHue": 320 }
  ]
}

```
After sending that payload I got the flag.
