
import socket
import json
from datetime import datetime

from database import initialize_database, save_can_message


HOST = "127.0.0.1"
PORT = 8765


def start_collector():
    initialize_database()

    print("AutoShield CAN Collector Started")
    print(f"Listening on {HOST}:{PORT}")
    print("Waiting for simulator connection...\n")

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    try:
        server.bind((HOST, PORT))
        server.listen(1)

        while True:
            connection, address = server.accept()
            print(f"Simulator connected: {address}")

            with connection:
                with connection.makefile("r", encoding="utf-8") as stream:
                    for line in stream:
                        try:
                            message = json.loads(line)

                            timestamp = datetime.now().isoformat(
                                timespec="milliseconds"
                            )

                            can_id = int(message["can_id"])
                            data = bytes.fromhex(message["data"])
                            dlc = len(data)

                            save_can_message(
                                timestamp,
                                can_id,
                                data.hex().upper(),
                                dlc
                            )

                            print(
                                f"TIME: {timestamp} | "
                                f"CAN ID: 0x{can_id:03X} | "
                                f"DLC: {dlc} | "
                                f"DATA: {data.hex().upper()} | "
                                f"STATUS: SAVED"
                            )

                        except (ValueError, KeyError, json.JSONDecodeError):
                            print("Invalid CAN message received.")

            print("Simulator disconnected.")

    except KeyboardInterrupt:
        print("\nCollector stopped.")

    finally:
        server.close()


if __name__ == "__main__":
    start_collector()
