#!/bin/bash

# Wait for the eMenorah web server.
until curl -fsS --max-time 5 http://127.0.0.1:5000/ > /dev/null 2>&1
do
    sleep 2
done

# Launch Chromium in kiosk mode.
exec /usr/bin/chromium \
    --ozone-platform=wayland \
    --kiosk \
    --noerrdialogs \
    --no-first-run \
    --disable-session-crashed-bubble \
    --user-data-dir="$HOME/.config/emenorah-chromium" \
    http://127.0.0.1:5000/
