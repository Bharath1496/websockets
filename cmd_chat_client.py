# import websocket
# import threading
# import time
# import uuid
# import sys

# # --- CONFIGURATION ---
# SERVER_IP = "192.168.2.181"
# PORT = 8282
# WS_URL = f"ws://{SERVER_IP}:{PORT}/ws"
# DESTINATION = "/topic/notifications"
# #DESTINATION = "/user/queue/private"

# SEND_TO = "/app/sendMessage"
# #SEND_TO = "/app/sendPrivate"

# USERNAME = "ullas"   # <- set your username here
# # ---------------------


# def build_connect_frame():
#     return (
#         "CONNECT\n"
#         "accept-version:1.2\n"
#         "heart-beat:0,0\n"
#         f"username:{USERNAME}\n"  # <- ADDED
#         "\n\x00"
#     )


# def build_subscribe_frame():
#     sub_id = str(uuid.uuid4())
#     return (
#         f"SUBSCRIBE\n"
#         f"id:{sub_id}\n"
#         f"destination:{DESTINATION}\n"
#         "ack:auto\n"
#         "\n\x00"
#     )


# def build_send_frame(message):
#     return (
#         "SEND\n"
#         f"destination:{SEND_TO}\n"
#         "content-type:text/plain\n"
#         "\n"
#         f"{message}\x00"
#     )


# # --- WebSocket Event Handlers ---
# def on_message(ws, message):
#     print(f"\n[RECEIVED] {message}")
#     print("> ", end="", flush=True)


# def on_open(ws):
#     print("\n--- WebSocket Connected ---")

#     # Send CONNECT frame with username
#     connect_frame = build_connect_frame()
#     ws.send(connect_frame)
#     print(f"[INFO] CONNECT frame sent with username '{USERNAME}'")

#     time.sleep(0.5)

#     # Subscribe to topic
#     sub_frame = build_subscribe_frame()
#     ws.send(sub_frame)
#     print(f"[INFO] SUBSCRIBED to {DESTINATION}")

#     # Start input thread
#     threading.Thread(target=user_input_thread, args=(ws,), daemon=True).start()


# def on_error(ws, error):
#     print(f"\n[ERROR] {error}")


# def on_close(ws, close_status_code, close_msg):
#     print("\n--- WebSocket Closed ---")
#     sys.exit()


# def user_input_thread(ws):
#     """Thread for sending messages."""
#     while True:
#         msg = input("> ")
#         if msg.lower() == "exit":
#             ws.close()
#             return

#         send_frame = build_send_frame(msg)
#         ws.send(send_frame)


# def start_client():
#     websocket.enableTrace(False)

#     ws = websocket.WebSocketApp(
#         WS_URL,
#         on_open=on_open,
#         on_message=on_message,
#         on_error=on_error,
#         on_close=on_close
#     )

#     ws.run_forever()


# if __name__ == "__main__":
#     print(f"Connecting to ws://{SERVER_IP}:{PORT}/ws ...")
#     start_client()


# import websocket
# import threading
# import time
# import uuid
# import sys

# # --- CONFIGURATION ---
# SERVER_IP = "192.168.2.181"
# PORT = 8282
# WS_URL = f"ws://{SERVER_IP}:{PORT}/ws"

# # 1. Update DESTINATION to subscribe to the private user queue
# DESTINATION = "/user/queue/private" 

# # 2. Ensure SEND_TO points to the private message mapping
# SEND_TO = "/app/sendPrivate" 

# USERNAME = "ullas"   # <- set your username here
# # ---------------------


# def build_connect_frame():
#     return (
#         "CONNECT\n"
#         "accept-version:1.2\n"
#         "heart-beat:0,0\n"
#         f"username:{USERNAME}\n"   # Sends the connecting user's name
#         "\n\x00"
#     )


# def build_subscribe_frame():
#     sub_id = str(uuid.uuid4())
#     # Uses the updated DESTINATION: /user/queue/private
#     return (
#         f"SUBSCRIBE\n"
#         f"id:{sub_id}\n"
#         f"destination:{DESTINATION}\n" 
#         "ack:auto\n"
#         "\n\x00"
#     )


# def build_send_frame(message):
#     return (
#         "SEND\n"
#         f"destination:{SEND_TO}\n"
#         "content-type:text/plain\n"
#         "\n"
#         f"{message}\x00"
#     )


# # --- WebSocket Event Handlers (No change needed here) ---
# def on_message(ws, message):
#     print(f"\n[RECEIVED] {message}")
#     print("> ", end="", flush=True)


# def on_open(ws):
#     print("\n--- WebSocket Connected ---")

#     # Send CONNECT frame with username
#     connect_frame = build_connect_frame()
#     ws.send(connect_frame)
#     print(f"[INFO] CONNECT frame sent with username '{USERNAME}'")

#     time.sleep(0.5)

#     # Subscribe to private queue
#     sub_frame = build_subscribe_frame()
#     ws.send(sub_frame)
#     print(f"[INFO] SUBSCRIBED to {DESTINATION}")

#     # Start input thread
#     threading.Thread(target=user_input_thread, args=(ws,), daemon=True).start()


# def on_error(ws, error):
#     print(f"\n[ERROR] {error}")


# def on_close(ws, close_status_code, close_msg):
#     print("\n--- WebSocket Closed ---")
#     sys.exit()


# # --- MODIFIED INPUT THREAD ---
# def user_input_thread(ws):
#     """Thread for sending private message requests."""
#     print("\n\n--- Private Message Instructions ---")
#     print("To request a private message, type: /p <target_username>")
#     print("Example: /p bob")
#     print("Type 'exit' to quit.")
#     print("----------------------------------")
    
#     while True:
#         try:
#             msg_input = input("> ")
#             if msg_input.lower() == "exit":
#                 ws.close()
#                 return

#             parts = msg_input.split(" ", 2)

#             if parts[0].lower() == "/p" and len(parts) >= 2:
#                 # Extract the target username
#                 target_user = parts[1]
                
#                 # Build the SEND frame using ONLY the target username as the payload
#                 # This matches your server-side method: sendPrivate(String targetUsername)
#                 send_frame = build_send_frame(target_user) 
                
#                 print(f"[INFO] Sending private request with payload (Target Username): '{target_user}'")

#                 # Send the crafted STOMP frame
#                 ws.send(send_frame)

#             else:
#                 print("[WARNING] Invalid command format. Please use: /p <target_username>")
#                 # Do NOT send the message if the format is wrong
            
#         except EOFError:
#             print("\nExiting...")
#             ws.close()
#             return
#         except Exception as e:
#             print(f"[ERROR] Sending message: {e}")


# def start_client():
#     websocket.enableTrace(False)

#     ws = websocket.WebSocketApp(
#         WS_URL,
#         on_open=on_open,
#         on_message=on_message,
#         on_error=on_error,
#         on_close=on_close
#     )

#     ws.run_forever()


# if __name__ == "__main__":
#     print(f"Connecting to ws://{SERVER_IP}:{PORT}/ws ...")
#     start_client()

import websocket
import threading
import time
import uuid
import sys

# --- CONFIGURATION ---
SERVER_IP = "192.168.2.181"
PORT = 8282
WS_URL = f"ws://{SERVER_IP}:{PORT}/ws"
DESTINATION = "/topic/python"
#DESTINATION = "/user/queue/private"
SEND_TO = "/app/sendMessage"
# ---------------------


def build_connect_frame():
    return (
        "CONNECT\n"
        "accept-version:1.2\n"
        "heart-beat:0,0\n"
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

    # Send CONNECT frame
    connect_frame = build_connect_frame()
    ws.send(connect_frame)
    print("[INFO] CONNECT frame sent")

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
    """Thread for sending user input messages."""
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


if _name_ == "_main_":
    print(f"Connecting to ws://{SERVER_IP}:{PORT}/ws ...")
    start_client()