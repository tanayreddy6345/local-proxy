# local-proxy
Setting up my own local proxy via proxy.py

A local proxy is used to pass traffic from a client to a host, both of which are on the same network or same wi-fi (hence making it a local proxy because clients not connected to your network cannot access this proxy)

## My setup
- Host: PC
- Client: laptop
- proxy: proxy.py
- host/client on same wi-fi
- find your hosts IP using ipconfig in cmd (this is your hostname)
- command to start proxy: python -m proxy --hostname 192.168.0.122 --port 8899 --basic-auth myname:MyStrongPass123 (example command/passwords)
- On the client open Firefox settings and input the post and hostname
- then open a site and Firefox will prompt to input the proxy username and password
- that's it now the traffic should pass through your host instead of your laptop. however since both are on same network (same public IP) it doesnt really matter cause passing traffic through client or host both look same.

## Workflow
Laptop -> PC (proxy.py) -> router (NAT) -> website 
and same thing backwards to receive data back to laptop

<img width="1920" height="1080" alt="host" src="https://github.com/user-attachments/assets/ab8cb34e-2423-4278-95ec-8edde60d322f" />

Important details in the project for future references:
- Private vs public network labels on your device determine how much the device trusts the network its on. private network label means that your device trusts the other devices on your same network (home wi-fi), and public network label means that your device is on a public network (café wi-fi) and needs to up its security.
- In our local proxy we need to set the host (our pc) to be on a private network in order to let windows know that it can trust the other devices and allow for proxy connections to get through.
- Each device on your wi-fi network are assigned similar local ip's but the last few digits are slightly different in order to uniquely identify that device on the network.
- When we send a request to a website NAT (network address translation) is carried out to swap your local ip into a public ip (which is given by your ISP) and when receive traffic NAT again swaps it back to your local ip.
- DO NOT SETUP port forwarding when you set up your local proxy as then strangers can crack your proxy password and username (as they are encrypted in base64) and it will allow them to pass their traffic through your host.
- if you do want to setup access to your host from outside network use tailscale which sets up a private network only between trusted devices
