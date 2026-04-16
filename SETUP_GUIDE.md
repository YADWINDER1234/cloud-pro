# Smart Portfolio Selector - Setup & Deployment Guide

## Table of Contents
1. [Local Development Setup](#local-development-setup)
2. [Testing the Application](#testing-the-application)
3. [AWS S3 Configuration](#aws-s3-configuration)
4. [Production Deployment](#production-deployment)
5. [Troubleshooting](#troubleshooting)

---

## Local Development Setup

### Requirements
- Python 3.8 or higher
- Windows, macOS, or Linux
- ~500MB disk space

### Step 1: Navigate to Project Directory

```bash
cd "Cloud Project"
```

### Step 2: Create Python Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

Your command prompt should now show `(venv)` prefix.

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

Verify installation:
```bash
pip list
```

You should see:
- Flask 2.3.0
- Werkzeug 2.3.0
- requests 2.31.0
- python-dotenv 1.0.0

### Step 4: Configure for Local Testing (Recommended)

Create a `.env` file in the project root:

```bash
# Windows (PowerShell)
@"
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=dev-secret-key-change-in-production
USE_LOCAL_RESUMES=True
PORT=5000
HOST=0.0.0.0
"@ | Out-File .env -Encoding UTF8

# macOS/Linux
cat > .env << EOF
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=dev-secret-key-change-in-production
USE_LOCAL_RESUMES=True
PORT=5000
HOST=0.0.0.0
EOF
```

### Step 5: Run the Application

```bash
python app.py
```

Expected output:
```
============================================================
Smart Portfolio Selector
============================================================
Server running at: http://localhost:5000
Debug mode: True
Resume source: Local file
S3 URL: N/A (using local)
============================================================
```

### Step 6: Open in Browser

Navigate to: **http://localhost:5000**

---

## Testing the Application

### Using Sample Data

The `sample_resumes.json` file contains 8 sample candidates with various skills.

### Sample Test Cases

#### Test Case 1: Python Developer

**Job Description:**
```
We are hiring a Python developer with expertise in SQL and Machine Learning.
Experience with TensorFlow and Pandas is required.
Flask framework experience is a plus.
AWS knowledge preferred.
Must have 3+ years of experience.
```

**Expected Result:**
- Best Candidate: Alice Johnson
- Skills: Python, SQL, Machine Learning, TensorFlow, Pandas, Flask
- High match score

#### Test Case 2: Backend Engineer

**Job Description:**
```
Seeking Senior Backend Engineer experienced in Java and Spring Boot.
AWS and Docker experience essential.
Kubernetes knowledge is required.
Rest API design experience preferred.
```

**Expected Result:**
- Best Candidate: Bob Smith
- Skills: Java, Spring Boot, AWS, Docker, Kubernetes, Rest API
- High match score

#### Test Case 3: Data Scientist

**Job Description:**
```
Data Science role requiring Python expertise.
Machine Learning and Deep Learning knowledge required.
Experience with PyTorch and NLP fundamentals.
Computer Vision projects preferred.
```

**Expected Result:**
- Best Candidate: Henry Martinez
- Skills: Python, Machine Learning, Deep Learning, PyTorch, NLP, Computer Vision
- High match score

### Debug Mode Features

When `FLASK_DEBUG=True`:
- Changes automatically reload the app
- Interactive debugger on errors
- Detailed error messages
- Console shows all requests/responses

**To disable debug mode in production:**

Edit `.env`:
```
FLASK_DEBUG=False
```

---

## AWS S3 Configuration

### Prerequisites
- AWS Account
- AWS CLI installed (optional but helpful)
- IAM permissions for S3

### Step 1: Create S3 Bucket

Via AWS Console:
1. Go to S3 service
2. Click "Create bucket"
3. Enter bucket name: `smart-portfolio-resumes` (must be globally unique)
4. Choose region: us-east-1 (recommended)
5. Click "Create bucket"

Via AWS CLI:
```bash
aws s3 mb s3://smart-portfolio-resumes --region us-east-1
```

### Step 2: Upload Resume JSON

**Via AWS Console:**
1. Open bucket
2. Click "Upload"
3. Select `sample_resumes.json`
4. Click "Upload"

**Via AWS CLI:**
```bash
aws s3 cp sample_resumes.json s3://smart-portfolio-resumes/resumes.json
```

### Step 3: Set Public Read Access (for demo)

**Option A: Public Read (Simple)**

Via AWS Console:
1. Click on `resumes.json`
2. Go to "Permissions" tab
3. Click "Make public"
4. Confirm

Via AWS CLI:
```bash
aws s3api put-object-acl --bucket smart-portfolio-resumes --key resumes.json --acl public-read
```

**Option B: Bucket Policy (More Secure)**

1. Go to Bucket → Permissions → Bucket Policy
2. Add policy:

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "PublicReadGetObject",
            "Effect": "Allow",
            "Principal": "*",
            "Action": "s3:GetObject",
            "Resource": "arn:aws:s3:::smart-portfolio-resumes/*"
        }
    ]
}
```

### Step 4: Get the S3 URL

The URL will be:
```
https://smart-portfolio-resumes.s3.amazonaws.com/resumes.json
```

Or regional:
```
https://smart-portfolio-resumes.s3.us-east-1.amazonaws.com/resumes.json
```

### Step 5: Update Application Configuration

Edit `.env`:
```
USE_LOCAL_RESUMES=False
S3_RESUME_URL=https://smart-portfolio-resumes.s3.amazonaws.com/resumes.json
```

### Step 6: Restart Application

```bash
# Stop current app (Ctrl+C)
# Restart
python app.py
```

Verify in logs:
```
Resume source: AWS S3
```

---

## Production Deployment

### Deployment to AWS EC2

#### Option 1: Manual Setup

**1. Launch EC2 Instance**

```bash
# Instance Type: t2.micro (free tier eligible)
# OS: Ubuntu 20.04 LTS
# Storage: 20 GB
# Security Group: Allow HTTP (80), HTTPS (443), SSH (22)
```

**2. Connect to Instance**

```bash
ssh -i your-key.pem ubuntu@your-ec2-public-ip
```

**3. Update System**

```bash
sudo apt update
sudo apt upgrade -y
```

**4. Install Dependencies**

```bash
# Python and pip
sudo apt install -y python3.9 python3-pip python3-venv

# Nginx (web server)
sudo apt install -y nginx

# Certbot (SSL/HTTPS)
sudo apt install -y certbot python3-certbot-nginx

# Other utilities
sudo apt install -y curl wget git
```

**5. Clone Repository**

```bash
cd /var/www
sudo git clone <your-repo-url> smart-portfolio-selector
cd smart-portfolio-selector
sudo chown -R ubuntu:ubuntu .
```

**6. Setup Virtual Environment**

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn
```

**7. Create .env File**

```bash
nano .env
```

Add:
```
FLASK_ENV=production
FLASK_DEBUG=False
SECRET_KEY=your-secure-random-key-here
S3_RESUME_URL=https://your-bucket.s3.amazonaws.com/resumes.json
USE_LOCAL_RESUMES=False
PORT=8000
HOST=0.0.0.0
```

**8. Test with Gunicorn**

```bash
gunicorn -w 4 -b 127.0.0.1:8000 app:app
```

Visit: `http://your-ec2-ip:8000`

**9. Setup Systemd Service**

Create `/etc/systemd/system/smart-portfolio.service`:

```bash
sudo nano /etc/systemd/system/smart-portfolio.service
```

Add:
```ini
[Unit]
Description=Smart Portfolio Selector
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/var/www/smart-portfolio-selector
Environment="PATH=/var/www/smart-portfolio-selector/venv/bin"
ExecStart=/var/www/smart-portfolio-selector/venv/bin/gunicorn -w 4 -b 127.0.0.1:8000 app:app
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl start smart-portfolio
sudo systemctl enable smart-portfolio
sudo systemctl status smart-portfolio
```

**10. Configure Nginx**

Create `/etc/nginx/sites-available/smart-portfolio`:

```bash
sudo nano /etc/nginx/sites-available/smart-portfolio
```

Add:
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /static {
        alias /var/www/smart-portfolio-selector/static;
    }
}
```

Enable site:
```bash
sudo ln -s /etc/nginx/sites-available/smart-portfolio /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

**11. Setup HTTPS with Let's Encrypt**

```bash
sudo certbot --nginx -d your-domain.com
```

This automatically updates Nginx config for HTTPS.

**12. Verify Deployment**

```bash
# Check service status
sudo systemctl status smart-portfolio

# Check Nginx
sudo systemctl status nginx

# View logs
sudo journalctl -u smart-portfolio -f

# Test connectivity
curl https://your-domain.com
```

#### Option 2: Docker Deployment

**1. Create Dockerfile**

Already included in project as `Dockerfile.example`:

```dockerfile
FROM python:3.9-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Expose port
EXPOSE 8000

# Run application
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:8000", "app:app"]
```

**2. Create docker-compose.yml**

```yaml
version: '3.8'

services:
  smart-portfolio:
    build: .
    ports:
      - "8000:8000"
    environment:
      FLASK_ENV: production
      FLASK_DEBUG: False
      S3_RESUME_URL: https://your-bucket.s3.amazonaws.com/resumes.json
      USE_LOCAL_RESUMES: False
    restart: unless-stopped
```

**3. Build and Run**

```bash
docker build -t smart-portfolio-selector .
docker run -p 8000:8000 smart-portfolio-selector
```

---

## Troubleshooting

### Application Won't Start

**Error: Address already in use**
```bash
# Find process using port 5000
netstat -ano | findstr :5000  # Windows
lsof -i :5000                 # macOS/Linux

# Kill process (Windows)
taskkill /PID <PID> /F

# Kill process (macOS/Linux)
kill -9 <PID>
```

**Error: ModuleNotFoundError: No module named 'flask'**
```bash
# Verify venv is activated
# Windows: (venv) should appear in command prompt
# Re-install dependencies
pip install -r requirements.txt
```

### S3 Connection Issues

**Error: 404 Not Found**
- Verify S3 URL exists and is accessible
- Check object permissions (must be public or have IAM access)

**Error: Timeout**
- Check internet connection
- Verify S3 bucket region
- Check CloudFront or CDN settings

### Low Match Scores

**Investigation Steps:**
1. Check resume data in `sample_resumes.json`
2. Verify skill names match (case-sensitive in algorithm)
3. Review job description - ensure it contains relevant skills
4. Check console for debugging output

**Solution:**
- Add more skills to resumes
- Use more common keywords in job descriptions
- Adjust matching algorithm threshold

### Frontend Not Loading

**Error: 404 Page Not Found**
- Verify Flask is running
- Check `templates/index.html` exists
- Visit `http://localhost:5000/`

**Error: JavaScript errors (F12 console)**
- Clear browser cache (Ctrl+Shift+Del)
- Hard refresh (Ctrl+F5)
- Check browser console for specific errors

### Database Issues (if using database)

Not applicable for current version. For future enhancement:

```bash
# Initialize database
flask db init
flask db migrate
flask db upgrade
```

---

## Performance Optimization Checklist

- [ ] Enable gzip compression in Nginx
- [ ] Implement Redis caching for resume data
- [ ] Minify CSS and JavaScript
- [ ] Use CDN for static files
- [ ] Implement rate limiting
- [ ] Add request logging
- [ ] Monitor server performance
- [ ] Setup automated backups
- [ ] Implement CI/CD pipeline

---

## Security Checklist

- [ ] Change SECRET_KEY in production
- [ ] Enable HTTPS/SSL
- [ ] Setup firewall rules
- [ ] Enable AWS S3 encryption
- [ ] Use IAM roles instead of access keys
- [ ] Enable application logging
- [ ] Setup monitoring and alerts
- [ ] Regular security updates
- [ ] Implement request validation
- [ ] Setup rate limiting

---

## Monitoring & Maintenance

### Logs Location

**Development:**
```bash
# Console output
python app.py
```

**Production (Systemd):**
```bash
sudo journalctl -u smart-portfolio -f
```

**Nginx:**
```bash
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log
```

### Health Check

```bash
# Simple check
curl http://localhost:5000/

# With timing
time curl http://localhost:5000/match -X POST -d '{"job_description":"test"}'
```

### Regular Maintenance

- [ ] Monthly: Review logs for errors
- [ ] Monthly: Update dependencies
- [ ] Quarterly: Security audit
- [ ] Quarterly: Performance analysis
- [ ] Annually: Major version upgrades

---

## Support & Resources

- **Flask Docs**: https://flask.palletsprojects.com/
- **AWS S3 Docs**: https://docs.aws.amazon.com/s3/
- **Gunicorn Docs**: https://gunicorn.org/
- **Nginx Docs**: https://nginx.org/en/docs/
- **Let's Encrypt**: https://letsencrypt.org/

---

**Last Updated**: 2024
**Author**: Smart Portfolio Selector Team
