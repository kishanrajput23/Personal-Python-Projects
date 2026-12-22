import datetime

import pywhatkit as kt

# display welcome msg
print("Let's Automate Whatsapp!")

# capture the target phone number (with country code, e.g. +919876543210)
p_num = input("Phone number (with country code, e.g. +91...): ").strip()

# capture the message
msg = input("Message: ").strip() or "Let's join MLH for Local Hack Day"

# WhatsApp Web needs some time to load, so by default schedule the message 2 minutes from now
send_at = datetime.datetime.now() + datetime.timedelta(minutes=2)
when = input(f"Send at (HH:MM, 24-hour) [{send_at:%H:%M}]: ").strip()
if when:
    hour, minute = (int(part) for part in when.split(":"))
else:
    hour, minute = send_at.hour, send_at.minute

# call the method: it opens WhatsApp Web in your browser and sends the message at the given time
kt.sendwhatmsg(p_num, msg, hour, minute, wait_time=20, tab_close=True)
