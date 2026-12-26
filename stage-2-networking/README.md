# Stage 2: Networking basics

## Mini project: trace the web

Fill in [network-report.md](network-report.md) with real command output from your machine.

1. For 3 websites: IP with `dig`, status code and server type with `curl -I`, hop count with `traceroute`
2. Run `python3 -m http.server 8000` in this folder (it already has `index.html`) and open it from your phone on the same Wi-Fi. On WSL2, you usually need port forwarding + a Windows Firewall rule for port 8000.
3. Start a second server on port 8000 at the same time and record the error.
4. Request a page that does not exist (e.g. `curl -i http://localhost:8000/nope`) and record the status code.

## Done when

- [ ] Your phone loaded the page from your laptop
- [ ] Every answer in the report is real output, not copied text

## Explain it

- **Why did your phone need your private IP and not `127.0.0.1`?**
  `127.0.0.1` (localhost) always points to the device making the request. On your phone, `127.0.0.1` points to the phone itself, not your laptop.
- **What happens, step by step, between typing a URL and the page loading?**
  The browser resolves the domain name to an IP using DNS, opens a TCP connection (and TLS handshake for HTTPS) to that IP and port, sends an HTTP request, receives the HTTP response, and renders the HTML/CSS/JS.
- **Why can two apps not share one port?**
  The OS uses the IP + port pair to decide which process gets incoming traffic. Allowing two apps to listen on the same IP and port would make it ambiguous where packets should go, so the second one fails with "Address already in use".
