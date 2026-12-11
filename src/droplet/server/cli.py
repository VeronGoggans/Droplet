import argparse
import uvicorn


def main():
    parser = argparse.ArgumentParser(
        prog='droplet',
        description='Droplet cache server'
    )

    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=50001)

    args = parser.parse_args()

    uvicorn.run(
        'droplet.http.app:app',
        host=args.host,
        port=args.port,
        workers=1,
        timeout_keep_alive=60
    )


if __name__ == '__main__':
    main()