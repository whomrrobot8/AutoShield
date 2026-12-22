
import socket
import json
import time
import random


HOST = "127.0.0.1"
PORT = 8765


def generate_can_message():
    """Generate synthetic vehicle CAN traffic."""

    can_id = random.choice([
        0x100,  # Engine ECU
        0x200,  # Brake ECU
        0x300,  # Transmission ECU
        0x400,  # Body Control Module
    ])

    data = bytes(
        random.randint(0, 255) for _ in range(8)
    )

    return {
        "can_id": can_id,
        "data": data.hex()
    }


def start_simulator():
    print("AutoShield CAN Simulator Started")
    print("Connecting to collector...")

    try:
        with socket.create_connection((HOST, PORT), timeout=5) as connection:
            print("Connected to AutoShield Collector!")
            print("Generating vehicle traffic...")
            print("Press CTRL+C to stop.\n")

            while True:
                message = generate_can_message()

                payload = json.dumps(message) + "\n"
                connection.sendall(payload.encode("utf-8"))

                print(
                    f"CAN ID: 0x{message['can_id']:03X} | "
                    f"DATA: {message['data'].upper()}"
                )

                time.sleep(0.5)

    except ConnectionRefusedError:
        print("ERROR: Collector is not running.")
    except KeyboardInterrupt:
        print("\nSimulator stopped.")
    except OSError as error:
        print(f"Connection error: {error}")


if __name__ == "__main__":
    start_simulator()
