# Python Network Automation — Lab-Safe Starter

Demonstrates configuration validation, inventory loading and offline backup from known lab outputs. **No live device changes and no credentials needed.**

```
python backup.py
python -m unittest discover -s tests -v
```

To extend with Netmiko/Ansible, use a private lab and explicit approval for device changes. Never commit passwords, production configs, tokens, or customer IPs. `output/` is ignored in Git.
