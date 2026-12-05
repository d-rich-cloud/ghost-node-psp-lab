# ghost-node-psp

Source: [d-rich-cloud/ghost-node-psp](https://github.com/d-rich-cloud/ghost-node-psp)

A portable lab terminal. An old PSP is the HUD (its browser). A Raspberry Pi 5 serves this page. A phone or tablet on the same lab SSID is an extra client for SSH and the same HUD.

| Piece | Role |
| --- | --- |
| PSP | Browser HUD. |
| Raspberry Pi 5 | Runs `ghost_node.py`. |
| Lab access point | Separate 2.4 GHz SSID, `<LAB_SSID>`, so the PSP has a network of its own. |
| Note 8 and Fire tablet | SSH to the Pi, open the same page, and run the field apps already used with this setup (Fing, Termius, Haven, Meshtastic). |

The page in git is a static HUD. The Nmap button and the model button only pop a placeholder alert. They are not connected to a scanner or a model.

## Lab network

1. Clients join `<LAB_SSID>`.
2. The Pi serves the HUD on port `5000`.
3. The PSP opens `http://192.168.x.x:5000`. Use the Pi's address on that SSID.

### Legacy Wi-Fi

Older handhelds sometimes join only a 2.4 GHz network, which is why the PSP gets its own SSID. WPA combined with TKIP is an obsolete design: the cipher is practical to attack, and it does not belong on a network that shares a passphrase or a route with the rest of a house. When a lab access point must keep an older client online, give that SSID its own passphrase, keep it from routing to anything else, and use WPA2 or WPA3 with AES (CCMP) for every client that can do it.

## Run

On the Pi, from this directory:

```bash
sudo apt update
sudo apt install -y python3 python3-pip
pip3 install -r requirements.txt
python3 ghost_node.py
```

`requirements.txt` lists Flask, which is the only dependency this file imports. Then browse to `http://192.168.x.x:5000`.

## Unauthenticated Flask page

`ghost_node.py` starts Flask's development server with no login:

- `host='0.0.0.0'` listens on every interface of the Pi.
- The port is `5000`.
- Nothing checks who asked.

Anyone who can route to that port can open the HUD. On a shared LAN, that is every other device. The buttons are placeholders today. If they are later wired to Nmap, a shell, or a model, the same URL becomes an open control panel.

Leave `debug` off. `debug=True` turns on an interactive debugger that can run code from the browser with no login. Do not forward port 5000 on a gateway, and do not put this process on the public internet. The built-in server is for a lab bench.

### Simple authentication recommendation

This is a recommendation. It is not turned on in `ghost_node.py`.

1. Keep the Pi on the isolated lab SSID. Do not also hang it on the rest of the network.
2. Bind to the lab address (`host='192.168.x.x'`) once that address is known, so the process is not listening on every interface.
3. Require a lab username and password from the environment. HTTP Basic Auth is enough for a bench page. Basic Auth without TLS is readable by anyone on that SSID, so the passphrase has to be unique to the lab and the SSID has to stay isolated. Add TLS (a reverse proxy on the Pi) if the page is reachable past that host.
4. Store `LAB_USER` and `LAB_PASSWORD` in the Pi's environment. Do not commit them.

Compare the presented secret with `hmac.compare_digest`. Treat an empty environment variable as "auth is not configured" and refuse the request, so a missing password does not become a blank password.

```python
import hmac
import os
from functools import wraps
from flask import request, Response

def requires_lab_auth(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        auth = request.authorization
        user = os.environ.get("LAB_USER", "")
        password = os.environ.get("LAB_PASSWORD", "")
        if (
            auth
            and user
            and password
            and hmac.compare_digest(auth.username, user)
            and hmac.compare_digest(auth.password, password)
        ):
            return view(*args, **kwargs)
        return Response(
            "Authentication required",
            401,
            {"WWW-Authenticate": 'Basic realm="lab"'},
        )
    return wrapped
```

Put `@requires_lab_auth` on a route only after those variables are set on the Pi.
