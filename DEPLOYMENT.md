# 🚀 DEPLOYMENT GUIDE

Complete guide to deploy Predictive Maintenance System to production.

## Local Development

### Setup
```bash
cd "c:\Users\mekal\OneDrive\Desktop\Predictive maintenance"

# Create virtual environment
python -m venv .venv

# Activate
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
npm install
```

### Run
```bash
# Terminal 1 - Backend
python backend_api.py

# Terminal 2 - Frontend
npm start
```

✅ Frontend: http://localhost:3000  
✅ Backend: http://localhost:5000

## Docker Deployment

### Prerequisites
- Docker Desktop installed
- docker-compose installed

### Deploy
```bash
docker-compose up --build
```

### Scale
```bash
# Run in background
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

## Cloud Deployment

### AWS

**Backend (Lambda):**
```bash
pip install zappa
zappa init
zappa deploy production
```

**Frontend (S3 + CloudFront):**
```bash
npm run build
aws s3 sync build/ s3://your-bucket/
```

### Heroku

**Login:**
```bash
heroku login
```

**Deploy Backend:**
```bash
heroku create your-app
git push heroku main
```

**Deploy Frontend to Vercel:**
```bash
npm i -g vercel
vercel
```

### Vercel (Frontend - Recommended)

```bash
# Login
vercel login

# Deploy
vercel

# Set environment variable
vercel env add REACT_APP_API_URL https://your-api.com
```

### Netlify (Frontend)

```bash
npm install -g netlify-cli
npm run build
netlify deploy --prod --dir=build
```

### Render or Railway

- Connect GitHub repo
- Auto-deploy on push
- Free tier available

## Manual Linux/Ubuntu Deployment

### Install Dependencies
```bash
sudo apt update
sudo apt install python3.10 python3-pip nodejs npm git -y
```

### Setup Application
```bash
cd /var/www
sudo git clone <repo> predictive-maintenance
cd predictive-maintenance
```

### Python Setup
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Systemd Service (Backend)

Create `/etc/systemd/system/predictive-maintenance.service`:
```ini
[Unit]
Description=Predictive Maintenance API
After=network.target

[Service]
User=www-data
WorkingDirectory=/var/www/predictive-maintenance
Environment="PATH=/var/www/predictive-maintenance/venv/bin"
ExecStart=/var/www/predictive-maintenance/venv/bin/gunicorn \
    -w 4 -b 0.0.0.0:5000 backend_api:app

[Install]
WantedBy=multi-user.target
```

### Enable Service
```bash
sudo systemctl daemon-reload
sudo systemctl enable predictive-maintenance
sudo systemctl start predictive-maintenance
sudo systemctl status predictive-maintenance
```

### Nginx Reverse Proxy

Create `/etc/nginx/sites-available/predictive-maintenance`:
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:3000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }

    location /api/ {
        proxy_pass http://localhost:5000/;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

### Enable & Test
```bash
sudo ln -s /etc/nginx/sites-available/predictive-maintenance \
    /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### SSL/HTTPS (Let's Encrypt)
```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d your-domain.com
```

## Windows Server Deployment

### NSSM (Non-Sucking Service Manager)

Download from: https://nssm.cc/

```powershell
# Backend Service
nssm install PredictiveMaintenanceAPI `
  "C:\apps\pm\venv\Scripts\python.exe" `
  "C:\apps\pm\backend_api.py"

# Frontend Service
nssm install PredictiveMaintenanceFrontend `
  "C:\apps\pm\node_modules\.bin\serve.cmd" `
  "-s build -l 3000"

# Start services
nssm start PredictiveMaintenanceAPI
nssm start PredictiveMaintenanceFrontend
```

## Environment Variables

### Backend (.env)
```
FLASK_ENV=production
FLASK_DEBUG=false
API_PORT=5000
WORKERS=4
```

### Frontend (.env)
```
REACT_APP_API_URL=https://api.your-domain.com
```

## Security Checklist

- [ ] HTTPS/SSL enabled
- [ ] Firewall configured
- [ ] API authentication added (optional)
- [ ] CORS properly configured
- [ ] Environment variables set
- [ ] Error logging enabled
- [ ] Database backups configured
- [ ] Monitor uptime

## Performance Optimization

### Backend
```bash
# Use Gunicorn with workers
gunicorn -w 4 -b 0.0.0.0:5000 backend_api:app

# Or use gevent for async
pip install gevent
gunicorn -w 4 -k gevent backend_api:app
```

### Frontend
```bash
# Build optimized bundle
npm run build

# Use Gzip compression
gzip -c build/index.html > build/index.html.gz
```

### Database
- Add caching (Redis)
- Use connection pooling
- Index prediction history

## Monitoring & Logs

### Backend Logs
```bash
# Systemd logs
sudo journalctl -u predictive-maintenance -f

# Application logs
tail -f /var/log/pm.log
```

### System Monitoring
```bash
# CPU & Memory
htop

# Disk usage
df -h

# Network
netstat -i
```

## Backup Strategy

### Database Backups
```bash
# Daily backup
0 2 * * * pg_dump dbname > /backup/pm-$(date +\%Y\%m\%d).sql
```

### Model Backups
```bash
# Backup trained models
cp model/maintenance_model.joblib /backup/
```

## CI/CD Pipeline

### GitHub Actions Example
```yaml
name: Deploy
on: [push]
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Build
        run: |
          pip install -r requirements.txt
          npm install
          npm run build
      - name: Deploy
        run: docker-compose up --build
```

## Scaling & Load Balancing

### Horizontal Scaling
```bash
# Run multiple backend instances
gunicorn -w 4 -b 0.0.0.0:5001 backend_api:app
gunicorn -w 4 -b 0.0.0.0:5002 backend_api:app
```

### Load Balancer (Nginx)
```nginx
upstream backend {
    server localhost:5000;
    server localhost:5001;
    server localhost:5002;
}

server {
    location /api/ {
        proxy_pass http://backend;
    }
}
```

## Disaster Recovery

### Restore from Backup
```bash
# Restore model
cp /backup/maintenance_model.joblib model/

# Restore database
psql dbname < /backup/pm-backup.sql

# Restart services
systemctl restart predictive-maintenance
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| High memory | Reduce worker count, add swap |
| Slow predictions | Check model loading, add caching |
| Connection errors | Check firewall, verify endpoints |
| SSL errors | Renew certificate: `certbot renew` |
| Service not starting | Check logs: `systemctl status service` |

## Cost Estimation

| Platform | Estimated Cost |
|----------|----------------|
| AWS | $50-200/month |
| Heroku | $50-300/month |
| Digital Ocean | $20-100/month |
| Vercel | Free-$20/month |
| Render | Free-$50/month |
| Netlify | Free-$50/month |

## Support & Maintenance

- Monitor uptime
- Track prediction accuracy
- Retrain model periodically
- Update dependencies
- Keep logs
- Regular backups
- Security patches

---

**Status**: Production Ready ✅  
**Last Updated**: February 1, 2026
