# Network Report

Fill each section below with real output from your own terminal.

## 1. Three websites

### Website 1: `<domain>`

- **`dig <domain> +short`:**
  ```text
  TODO: paste output
  ```
- **`curl -I https://<domain>`:**
  ```text
  TODO: paste status code and server header
  ```
- **`traceroute <domain>` (hop count):**
  ```text
  TODO: paste hop count
  ```

### Website 2: `<domain>`

- **`dig <domain> +short`:**
  ```text
  TODO: paste output
  ```
- **`curl -I https://<domain>`:**
  ```text
  TODO: paste status code and server header
  ```
- **`traceroute <domain>` (hop count):**
  ```text
  TODO: paste hop count
  ```

### Website 3: `<domain>`

- **`dig <domain> +short`:**
  ```text
  TODO: paste output
  ```
- **`curl -I https://<domain>`:**
  ```text
  TODO: paste status code and server header
  ```
- **`traceroute <domain>` (hop count):**
  ```text
  TODO: paste hop count
  ```

## 2. Serving `index.html` to phone

- Private IP used: `TODO`
- Command run: `python3 -m http.server 8000`
- WSL2 / firewall issue (if any) and how I fixed it:
  ```text
  TODO: describe what happened
  ```

## 3. Second server on port 8000

```text
TODO: paste error (e.g. OSError: [Errno 98] Address already in use)
```

## 4. Non-existent page

- Command: `curl -i http://localhost:8000/does-not-exist`
- Status code: `TODO` (expected: `404 Not Found`)
