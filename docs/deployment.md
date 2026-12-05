# Deployment

This guide covers the GitHub Pages frontend and the FastAPI user service.

## GitHub Pages

The `deploy-site` workflow checks the repository, builds the frontend with base path `/grafit/`, and publishes `web/dist`. The production API address is supplied through `VITE_API_BASE_URL`.

## API service

| Setting              | Value                                       |
| :------------------- | :------------------------------------------ |
| Repository directory | `/opt/grafit`                               |
| Listen address       | `127.0.0.1:8000`                            |
| Unit source          | `deploy/grafit-api.service`                 |
| Installed unit       | `~/.config/systemd/user/grafit-api.service` |

Install the service with these commands:

```bash
git clone https://github.com/athaurian/grafit.git /opt/grafit
cd /opt/grafit
make install
make build
mkdir -p ~/.config/systemd/user
cp deploy/grafit-api.service ~/.config/systemd/user/grafit-api.service
systemctl --user daemon-reload
systemctl --user enable --now grafit-api
```

Restart the service after changing Python source or course JSON. Course discovery runs during process import.

```bash
systemctl --user restart grafit-api
journalctl --user -u grafit-api
```

The API listens only on loopback. HTTPS proxy configuration is outside this repository. Point the existing proxy at `127.0.0.1:8000`. The API accepts cross-origin requests only from the Pages origin `https://athaurian.github.io` through CORS.
