from sys import argv

HOST = argv[1] if len(argv) > 1 else "127.0.0.1"
PORT = int(argv[2]) if len(argv) > 2 else 8080

ADDRESS = (HOST, PORT)
POOL_SIZE = int(argv[3]) if len(argv) > 3 else 10

