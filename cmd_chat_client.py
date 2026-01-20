import websocket
import threading
import time
import uuid
import sys

# --- CONFIGURATION ---
SERVER_IP = "192.168.2.181"
PORT = 8282
WS_URL = f"ws://{SERVER_IP}:{PORT}/ws"
# DESTINATION = "/topic/notifications"
DESTINATION = "/user/queue/private"

SEND_TO = "/app/sendMessage"
USERNAME = "ullas"   # <- set your username here
# ---------------------


def build_connect_frame():
    return (
        "CONNECT\n"
        "accept-version:1.2\n"
        "heart-beat:0,0\n"
        f"username:{USERNAME}\n"  # <- ADDED
        "\n\x00"
    )


def build_subscribe_frame():
    sub_id = str(uuid.uuid4())
    return (
        f"SUBSCRIBE\n"
        f"id:{sub_id}\n"
        f"destination:{DESTINATION}\n"
        "ack:auto\n"
        "\n\x00"
    )


def build_send_frame(message):
    return (
        "SEND\n"
        f"destination:{SEND_TO}\n"
        "content-type:text/plain\n"
        "\n"
        f"{message}\x00"
    )


# --- WebSocket Event Handlers ---
def on_message(ws, message):
    print(f"\n[RECEIVED] {message}")
    print("> ", end="", flush=True)


def on_open(ws):
    print("\n--- WebSocket Connected ---")

    # Send CONNECT frame with username
    connect_frame = build_connect_frame()
    ws.send(connect_frame)
    print(f"[INFO] CONNECT frame sent with username '{USERNAME}'")

    time.sleep(0.5)

    # Subscribe to topic
    sub_frame = build_subscribe_frame()
    ws.send(sub_frame)
    print(f"[INFO] SUBSCRIBED to {DESTINATION}")

    # Start input thread
    threading.Thread(target=user_input_thread, args=(ws,), daemon=True).start()


def on_error(ws, error):
    print(f"\n[ERROR] {error}")


def on_close(ws, close_status_code, close_msg):
    print("\n--- WebSocket Closed ---")
    sys.exit()


def user_input_thread(ws):
    """Thread for sending messages."""
    while True:
        msg = input("> ")
        if msg.lower() == "exit":
            ws.close()
            return

        send_frame = build_send_frame(msg)
        ws.send(send_frame)


def start_client():
    websocket.enableTrace(False)

    ws = websocket.WebSocketApp(
        WS_URL,
        on_open=on_open,
        on_message=on_message,
        on_error=on_error,
        on_close=on_close
    )

    ws.run_forever()


if __name__ == "__main__":
    print(f"Connecting to ws://{SERVER_IP}:{PORT}/ws ...")
    start_client()
