# GitHub Codespaces Desktop

## Quick Start

1. **Push this folder to GitHub**
2. **Open in Codespaces** (green Code button > Codespaces > Create)
3. **Wait 2-3 minutes** for container build
4. **Access desktop** via port 6080 (auto-opens in browser)

## What You Get

- **Ubuntu desktop** with XFCE
- **Pre-installed**: Firefox, LibreOffice, GIMP, Gedit
- **VNC access**: Browser (6080) or VNC client (5901)
- **Password**: `desktop`

## Limitations

- **60 hours/month** free tier
- **No persistence** of installed apps between rebuilds
- **Files persist** in `/workspaces` folder

## Install More Apps

```bash
# In Codespaces terminal
sudo apt install -y vlc code blender
```

## Access Methods

### Browser (Recommended)
- Port 6080 auto-opens
- No additional software needed

### VNC Client
- Connect to: `your-codespace-url:5901`
- Password: `desktop`
