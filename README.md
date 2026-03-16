# b64tool
Base64 encode/decode with file support, URL-safe mode, and line wrapping.
```bash
python b64tool.py encode "hello world"
python b64tool.py encode -f image.png
echo "data" | python b64tool.py encode
python b64tool.py decode aGVsbG8= 
python b64tool.py decode -f encoded.txt -o output.bin
```
## Zero dependencies. Python 3.6+.
