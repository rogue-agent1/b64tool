#!/usr/bin/env python3
"""b64tool - Base64 encode/decode with file support."""
import argparse, base64, sys

def main():
    p = argparse.ArgumentParser(description='Base64 encode/decode')
    sub = p.add_subparsers(dest='cmd')
    
    enc = sub.add_parser('encode', help='Encode to base64')
    enc.add_argument('input', nargs='?', help='String or file path')
    enc.add_argument('-f', '--file', action='store_true', help='Treat input as file path')
    enc.add_argument('-u', '--url-safe', action='store_true', help='URL-safe encoding')
    enc.add_argument('-w', '--wrap', type=int, default=76, help='Line wrap width (0=none)')
    
    dec = sub.add_parser('decode', help='Decode from base64')
    dec.add_argument('input', nargs='?', help='Base64 string')
    dec.add_argument('-f', '--file', action='store_true')
    dec.add_argument('-o', '--output', help='Output file')
    dec.add_argument('-u', '--url-safe', action='store_true')
    
    args = p.parse_args()
    if not args.cmd: p.print_help(); return
    
    if args.cmd == 'encode':
        if args.input and args.file:
            with open(args.input, 'rb') as f: data = f.read()
        elif args.input:
            data = args.input.encode()
        else:
            data = sys.stdin.buffer.read()
        fn = base64.urlsafe_b64encode if args.url_safe else base64.b64encode
        result = fn(data).decode()
        if args.wrap:
            lines = [result[i:i+args.wrap] for i in range(0, len(result), args.wrap)]
            result = '\n'.join(lines)
        print(result)
    elif args.cmd == 'decode':
        if args.input and args.file:
            with open(args.input) as f: b64 = f.read().strip()
        elif args.input:
            b64 = args.input
        else:
            b64 = sys.stdin.read().strip()
        fn = base64.urlsafe_b64decode if args.url_safe else base64.b64decode
        data = fn(b64)
        if args.output:
            with open(args.output, 'wb') as f: f.write(data)
            print(f"Decoded {len(data)} bytes to {args.output}")
        else:
            sys.stdout.buffer.write(data)
            if data[-1:] != b'\n': sys.stdout.write('\n')

if __name__ == '__main__':
    main()
