
# eMenorah

### A Digital Festival of Lights

eMenorah is an open-source digital Hanukkah menorah
designed for Raspberry Pi and an external display.

It combines traditional Hanukkah imagery with modern
technology, providing animated candlelight, live Hebrew
and Gregorian calendars, and local candle-lighting times.

## Current Release

Version 0.1.0 — Initial Public Release

## Features

- Traditional antique-brass menorah
- Animated flickering candle flames
- Randomized red, white, blue, and yellow candles
- Manual candle-lighting controls
- Full-screen side-by-side display
- Live clock and Gregorian calendar
- Hebrew calendar in English and Hebrew
- Hebrew date rollover at sunset
- Hebcal API integration
- Automatic detection of Hanukkah dates and nights
- Location-based candle-lighting calculations
- Friday and Saturday lighting adjustments
- Support for automatic startup using systemd
- Chromium kiosk mode
- Hidden mouse cursor

## Hardware Requirements

- Raspberry Pi 3 or newer
- MicroSD card (32 GB recommended)
- HDMI-compatible display
- Raspberry Pi power supply
- Internet connection
- Keyboard for manual candle controls

Developed and tested on Raspberry Pi 3 hardware
using a 15-inch external display.

## Software Requirements

- Raspberry Pi OS with Desktop
- Python 3
- Flask
- Requests
- Chromium
- curl
- Git

## Installation

Update the package list:

    sudo apt update

Install the required packages:

    sudo apt install -y python3-flask python3-requests chromium curl git

Download or clone this repository.

Open a terminal in the project directory.

Start the application:

    python3 app.py

Open Chromium and navigate to:

    http://127.0.0.1:5000/

Press F11 to enter full-screen mode.

## Keyboard Controls

| Key | Function |
| --- | --- |
| 1-8 | Select Hanukkah night |
| 0 | Remove all candles |
| R | Randomize candle colors |
| L | Light or extinguish candles |
| F5 | Refresh the display |
| F11 | Toggle browser full-screen mode |

## Location Configuration

The default location is Orlando, Florida, USA.

To customize the location, edit the following
variables in app.py:

- LATITUDE
- LONGITUDE
- TIMEZONE
- LOCATION

Also update the America/New_York timezone references
in index.html to match your location.

## Candle-Lighting Times

Calendar and sunset information is provided by Hebcal.

The current release uses the following defaults:

- Friday: 18 minutes before sunset
- Saturday: 42 minutes after sunset
- Other evenings: sunset

Lighting customs vary by community. Users should
verify these times against their local traditions.


## Automatic Startup

eMenorah can automatically launch when the
Raspberry Pi boots, without requiring SSH or
manual intervention.

### 1. Prepare the Startup Script

From the project directory, run:

    chmod +x start-kiosk.sh

### 2. Configure the Systemd Service

Open the included service template:

    nano deploy/emenorah.service

Replace YOUR_USERNAME with your Linux username.
Adjust the project directory paths if necessary.

Install and enable the service:

    sudo cp deploy/emenorah.service /etc/systemd/system/
    sudo systemctl daemon-reload
    sudo systemctl enable --now emenorah.service

Verify that the service is running:

    sudo systemctl status emenorah.service --no-pager

The service should report active (running).

### 3. Configure Chromium Kiosk Mode

Create the desktop autostart directory:

    mkdir -p ~/.config/autostart

Open the included desktop configuration:

    nano deploy/emenorah.desktop

Replace YOUR_USERNAME with your Linux username.
Adjust the project directory path if necessary.

Install the desktop configuration:

    cp deploy/emenorah.desktop ~/.config/autostart/

The startup script waits for the local web server
before launching Chromium in full-screen kiosk mode.

### 4. Configure the Raspberry Pi Desktop

Run:

    sudo raspi-config

Configure the Raspberry Pi to boot into the desktop
with automatic login enabled.

Under Display Options, disable Screen Blanking.

### 5. Test Automatic Startup

Reboot the Raspberry Pi:

    sudo reboot

eMenorah should automatically open in full-screen
mode once the desktop and backend are ready.

### Managing the Backend

Restart the application after modifying app.py:

    sudo systemctl restart emenorah.service

Stop the application:

    sudo systemctl stop emenorah.service

View application logs:

    sudo journalctl -u emenorah.service -n 50 --no-pager

### Disabling Automatic Startup

Remove the desktop autostart configuration:

    rm ~/.config/autostart/emenorah.desktop

Disable and stop the backend service:

    sudo systemctl disable --now emenorah.service

The application files will remain installed and
can still be launched manually.


## Future-Year Compatibility

Hanukkah dates are retrieved dynamically from Hebcal.

The calendar backend is designed to recognize
Hanukkah in future years without requiring annual
changes to the source code.

## Known Limitations

- Candle lighting is currently controlled manually.
- The display initially opens with first-night candles.
- Candle colors are randomized when the page reloads.
- Candle states are not yet saved between sessions.
- Internet access is required for fresh calendar data.
- Location settings require manual configuration.
- Some browser keyboard shortcuts conflict with
  the application's keyboard controls.
- Lighting-time defaults may differ from local customs.
- The mouse cursor may briefly appear at startup.
- Compatibility with other hardware is not yet tested.

## Development Roadmap

### Version 0.2.0

- Automatic nightly candle lighting
- Sequential candle-lighting animation
- Persistent nightly candle colors

### Version 0.3.0

- Instrumental Hanukkah melodies
- Scheduled audio playback
- Audio and volume controls

### Future Releases

- Offline calendar caching
- User-friendly location configuration
- Customizable lighting traditions
- Simplified installation
- Remote controls
- Expanded hardware compatibility

## Technologies

- Python
- Flask
- HTML
- CSS
- JavaScript
- SVG
- Hebcal API
- Chromium
- systemd

## Acknowledgments

Special thanks to Hebcal for providing Jewish
calendar information and astronomical calculations.

https://www.hebcal.com/

This project was developed with assistance from
ChatGPT and Google Gemini.

## Disclaimer

eMenorah is a decorative and educational digital
display. It is not intended to replace traditional
ritual candle lighting or authoritative guidance
on religious observance.

## License

MIT License

---

חנוכה שמח

Happy Hanukkah!
