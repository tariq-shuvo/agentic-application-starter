# Setup, Testing & Deployment

## 1. GitHub Repository Secrets
Configure these secrets in GitHub under **Settings > Secrets and variables > Actions**:

- `UBUNTU_HOST`: Target Ubuntu server IP address or domain name.
- `UBUNTU_USER`: SSH login user on the server (for example, `deploy`).
- `UBUNTU_SSH_KEY`: Private SSH key corresponding to the public key in `~/.ssh/authorized_keys`.
- `UBUNTU_PORT`: SSH port number (default is `22`).
- `DEPLOY_PATH`: Server directory path where `docker-compose.yml` and `.env` live (for example, `/opt/app-name`).

## 2. One-Time Ubuntu Server Bootstrap
Run these steps once on a fresh Ubuntu server before the first automated deployment:

```bash
# Create a dedicated non-root deploy user and add it to the docker group
sudo adduser --disabled-password --gecos "" deploy
sudo usermod -aG docker deploy

# Prepare SSH directory and permissions for the deploy user
sudo mkdir -p /home/deploy/.ssh
sudo chmod 700 /home/deploy/.ssh
sudo chown -R deploy:deploy /home/deploy/.ssh

# Create deployment directory and assign ownership to the deploy user
sudo mkdir -p /opt/app-name
sudo chown -R deploy:deploy /opt/app-name