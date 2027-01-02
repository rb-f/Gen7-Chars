# Gen7-Chars

Code used for generating Character SVGs for The Zoo of Numbers Generation 7

## Dependencies

- Python 3.14 or higher (older versions may work, but we don't guarantee it will work)
- The following Python libraries:
   - drawsvg (`python3 -m pip install "drawsvg[all]"`, license: MIT)
   - svgpathtools (`python3 -m pip install svgpathtools`, license: MIT)
   
You should use the Latest release for receiving improvements. We do not support using older versions as they may contain unpatched unexpected behavior.

## How to use

When you run the script, you will be asked for a single number or range. A single number can be anything like `42` or `1234`, while a range can be like `51-100` or `1-10`. You should be cautious when choosing a range that is too big, as it may create a lot of clutter in the output folder. As a precaution, the program will ask you for your confirmation when attempting to generate a lot of files at once (500+ files). For your safety, you can only generate up to 10,000 files at once.

### Example Output

| Value | Output |
| --- | --- |
| 5 | ![Output of 5](samples/5.svg) |
| 83 | ![Output of 83](samples/83.svg) |

That's cute, isn't it?

## License

The code used for generating The Zoo of Numbers Gen 7 characters are licensed under the MIT license. You may use the code for any purpose, as long as the copyright notice is included in your derivative.

```
MIT License

Copyright (c) 2027 rb-f

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

Official The Zoo of Numbers Gen 7 characters are licensed under CC BY-4.0. Official The Zoo of Numbers characters have an SVG comment stating that it's an official character. The licensing for unofficial characters may vary.