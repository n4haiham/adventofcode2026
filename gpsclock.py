#!/usr/bin/env python3

import curses
import socket
import json
import time
from datetime import datetime, timezone

GPS_HOST = "localhost"
GPS_PORT = 2947

DIGITS = {
    "0": [" ███ ", "█   █", "█   █", "█   █", " ███ "],
    "1": ["  █  ", " ██  ", "  █  ", "  █  ", " ███ "],
    "2": [" ███ ", "    █", " ███ ", "█    ", "█████"],
    "3": ["████ ", "    █", " ███ ", "    █", "████ "],
    "4": ["█   █", "█   █", "█████", "    █", "    █"],
    "5": ["█████", "█    ", "████ ", "    █", "████ "],
    "6": [" ███ ", "█    ", "████ ", "█   █", " ███ "],
    "7": ["█████", "    █", "   █ ", "  █  ", "  █  "],
    "8": [" ███ ", "█   █", " ███ ", "█   █", " ███ "],
    "9": [" ███ ", "█   █", " ████", "    █", " ███ "],
    ":": ["   ", " █ ", "   ", " █ ", "   "],
    "-": ["     ", "     ", "█████", "     ", "     "],
}


def center(screen, row, text, attr=0):
    height, width = screen.getmaxyx()

    if 0 <= row < height - 1:
        text = text[:width - 1]
        col = max(0, (width - len(text)) // 2)
        screen.addstr(row, col, text, attr)


def main(screen):
    curses.curs_set(0)
    curses.start_color()
    curses.use_default_colors()

    curses.init_pair(1, curses.COLOR_GREEN, -1)
    curses.init_pair(2, curses.COLOR_RED, -1)
    curses.init_pair(3, curses.COLOR_CYAN, -1)

    screen.nodelay(True)

    sock = None
    buffer = ""
    gps_time = None
    received_at = 0
    mode = 0
    satellites_used = 0
    satellites_visible = 0
    next_connect = 0

    try:
        while True:
            now = time.monotonic()

            # Connect or reconnect to GPSD
            if sock is None and now >= next_connect:
                next_connect = now + 3

                try:
                    sock = socket.create_connection(
                        (GPS_HOST, GPS_PORT), timeout=0.5
                    )

                    sock.sendall(
                        b'?WATCH={"enable":true,"json":true};\n'
                    )

                    sock.setblocking(False)
                    buffer = ""
                    mode = 0
                    gps_time = None

                except OSError:
                    if sock:
                        sock.close()
                    sock = None

            # Read GPSD messages
            if sock:
                try:
                    data = sock.recv(65536)

                    if not data:
                        raise ConnectionError()

                    buffer += data.decode(
                        "utf-8", errors="replace"
                    )

                    while "\n" in buffer:
                        line, buffer = buffer.split("\n", 1)

                        try:
                            msg = json.loads(line)
                        except ValueError:
                            continue

                        if msg.get("class") == "TPV":
                            mode = msg.get("mode", 0)

                            if "time" in msg and mode >= 2:
                                try:
                                    gps_time = datetime.fromisoformat(
                                        msg["time"].replace(
                                            "Z", "+00:00"
                                        )
                                    )
                                    received_at = time.monotonic()
                                except ValueError:
                                    pass

                        elif msg.get("class") == "SKY":
                            sats = msg.get("satellites", [])
                            satellites_visible = len(sats)
                            satellites_used = sum(
                                1 for sat in sats
                                if sat.get("used", False)
                            )

                except BlockingIOError:
                    pass

                except OSError:
                    sock.close()
                    sock = None
                    mode = 0

            valid = (
                sock is not None
                and gps_time is not None
                and mode >= 2
                and time.monotonic() - received_at < 5
            )

            screen.erase()

            color = curses.color_pair(1 if valid else 2)
            height, width = screen.getmaxyx()
            top = max(0, (height - 17) // 2)

            center(
                screen, top,
                "N4HAI GPS CLOCK",
                curses.color_pair(3) | curses.A_BOLD
            )

            clock = (
                gps_time.astimezone(timezone.utc).strftime("%H:%M:%S")
                if valid else "--:--:--"
            )

            if width >= 45:
                for row in range(5):
                    text = " ".join(
                        DIGITS[c][row] for c in clock
                    )
                    center(
                        screen, top + 2 + row,
                        text, color | curses.A_BOLD
                    )
            else:
                center(
                    screen, top + 4,
                    clock, color | curses.A_BOLD
                )

            center(screen, top + 8, "UTC / ZULU", color)

            if valid:
                center(
                    screen, top + 9,
                    gps_time.astimezone(timezone.utc).strftime(
                        "%A, %B %d, %Y"
                    )
                )

                center(
                    screen, top + 11,
                    f"GPS STATUS: {mode}D FIX", color
                )

                center(
                    screen, top + 13,
                    gps_time.astimezone().strftime(
                        "Local: %H:%M:%S %Z"
                    )
                )
            else:
                center(
                    screen, top + 11,
                    "WAITING FOR VALID GPS TIME", color
                )

            center(
                screen, top + 12,
                f"Satellites: {satellites_used} used / "
                f"{satellites_visible} visible"
            )

            center(
                screen, top + 16,
                "Press Q to quit"
            )

            screen.refresh()

            if screen.getch() in (ord("q"), ord("Q"), 27):
                break

            time.sleep(0.1)

    finally:
        if sock:
            sock.close()


if __name__ == "__main__":
    curses.wrapper(main)
