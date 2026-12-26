# Stage 8: Cloud basics on AWS and Azure

## Before you start

- [ ] MFA on for your root account
- [ ] Billing budget alert set at $1
- [ ] Current free-tier limits read for the services you will use

## Mini project: your app on the internet

1. Launch a small free-tier-eligible Ubuntu VM on AWS in the Mumbai region (`ap-south-1`)
2. Open only port `22` (from your own IP only) and port `80` (`0.0.0.0/0`)
3. SSH in, install Docker, and run the quote API on port 80:
   ```bash
   sudo apt update && sudo apt install -y docker.io
   sudo docker run -d --restart unless-stopped -p 80:8080 ghcr.io/jayesh-kandpal/quote-api:latest
   ```
4. Open `http://<public-ip>` from your phone on mobile data (not Wi-Fi)
5. Do the same on Azure with student credit and compare the two below
6. Delete every resource you created and check the billing page

## Done when

- [ ] The app loaded on mobile data from a cloud VM
- [ ] Everything is deleted and the bill is $0
- [ ] The table below lists every resource you created

## Explain it

- **What happened before you opened port 80, and why?**
  The browser timed out because the VM firewall (Security Group / NSG) drops incoming traffic on port 80 unless explicitly allowed.
- **Why restrict SSH to your own IP?**
  Leaving port 22 open to the whole internet exposes the VM to constant brute-force login attempts.
- **Name two things that would keep charging you if you forgot to delete them**
  An unattached EBS/managed disk volume, a static/elastic public IP address (when unattached or billed separately), or a NAT gateway / load balancer.

## Resources I created

| Cloud | Resource | Deleted? |
| --- | --- | --- |
| AWS | _e.g. EC2 t2.micro / Security Group / EBS volume_ | _Yes/No_ |
| Azure | _e.g. Ubuntu VM / NSG / Public IP / Resource Group_ | _Yes/No_ |

## AWS vs Azure in 5 lines

1. _TODO: compare VM creation flow_
2. _TODO: compare networking/firewall naming (Security Group vs NSG)_
3. _TODO: compare cleanup (manual delete vs deleting the Resource Group)_
4. _TODO: compare free tier / student credit experience_
5. _TODO: which one you preferred and why_
