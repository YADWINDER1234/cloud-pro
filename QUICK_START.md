# Smart Portfolio Selector - Quick Start Guide

## 🚀 Get Started in 5 Minutes

### For Windows Users

**Step 1: Double-click `setup.bat`**

```
setup.bat
```

This will automatically:
- Create a Python virtual environment
- Install all dependencies
- Create a `.env` file for local testing

**Step 2: Run the application**

```bash
python app.py
```

**Step 3: Open your browser**

Navigate to: **http://localhost:5000**

---

### For macOS / Linux Users

**Step 1: Run the setup script**

```bash
chmod +x setup.sh
./setup.sh
```

**Step 2: Activate virtual environment**

```bash
source venv/bin/activate
```

**Step 3: Run the application**

```bash
python app.py
```

**Step 4: Open your browser**

Navigate to: **http://localhost:5000**

---

## 📝 Test the Application

Try this sample job description:

```
We are looking for a Python developer with SQL and Machine Learning experience.
Experience with TensorFlow and Pandas is required.
Flask or Django experience is a plus.
AWS knowledge preferred.
Must have 3+ years of experience.
```

**Expected Result:**
- Candidate: Alice Johnson
- Score: High (70%+)
- Skills: Python, SQL, Machine Learning, TensorFlow, Pandas, Flask

---

## 🔧 Configuration for AWS S3

Want to use your own S3 bucket?

### Step 1: Create S3 Bucket & Upload Resumes

1. Go to AWS S3 Console
2. Create a bucket: `my-resumes-bucket`
3. Upload your `resumes.json` file
4. Make file public (set object ACL to public-read)

### Step 2: Get Your S3 URL

Example:
```
https://my-resumes-bucket.s3.amazonaws.com/resumes.json
```

### Step 3: Update Configuration

Edit `.env`:
```
USE_LOCAL_RESUMES=False
S3_RESUME_URL=https://my-resumes-bucket.s3.amazonaws.com/resumes.json
```

### Step 4: Restart Application

```bash
# Stop app (Ctrl+C)
# Restart
python app.py
```

---

## 📂 Resume Data Format

Create `resumes.json` with this format:

```json
[
  {
    "name": "John Doe",
    "skills": ["Python", "SQL", "Machine Learning"]
  },
  {
    "name": "Jane Smith",
    "skills": ["Java", "Spring Boot", "AWS"]
  }
]
```

---

## 🧪 Test the API Programmatically

### Using Python

```bash
python test_api.py
```

This runs 8 comprehensive tests automatically.

### Using curl

```bash
curl -X POST http://localhost:5000/match \
  -H "Content-Type: application/json" \
  -d '{
    "job_description": "Python developer with SQL experience"
  }'
```

### Using Postman

1. Import as POST request
2. URL: `http://localhost:5000/match`
3. Headers: `Content-Type: application/json`
4. Body (raw JSON):
```json
{
  "job_description": "We need a Python developer with SQL and ML experience"
}
```

---

## 📊 Project Files

| File | Purpose |
|------|---------|
| `app.py` | Flask backend application |
| `templates/index.html` | Frontend HTML |
| `static/style.css` | Dark theme styling |
| `static/script.js` | JavaScript logic |
| `requirements.txt` | Python dependencies |
| `sample_resumes.json` | Sample resume data |
| `README.md` | Full documentation |
| `SETUP_GUIDE.md` | Detailed setup instructions |
| `API_DOCUMENTATION.md` | API reference |
| `test_api.py` | API test suite |

---

## 🛠️ Common Tasks

### Stop the Application

Press `Ctrl+C` in the terminal

### Deactivate Virtual Environment

```bash
deactivate
```

### Check Python Version

```bash
python --version
```

### Install/Update Dependencies

```bash
pip install -r requirements.txt
```

### View Logs

When running Flask:
- Logs appear in the terminal
- Flask will show request information
- Errors are displayed in detail

### Enable Debug Mode

In `.env`:
```
FLASK_DEBUG=True
```

### Disable Debug Mode (Production)

In `.env`:
```
FLASK_DEBUG=False
```

---

## 🐳 Using Docker (Optional)

### Build Docker Images

```bash
docker build -t smart-portfolio .
```

### Run with Docker Compose

```bash
docker-compose up
```

### Access Application

- http://localhost:8000 (with Docker)

### Stop Docker

```bash
docker-compose down
```

---

## 📈 Performance Metrics

| Metric | Expected |
|--------|----------|
| Page Load | < 1s |
| Match Search | < 2s |
| Max Candidates | 1000+ |
| Max Users | 100+ concurrent |

---

## 🔒 Security Features

- Input validation on all endpoints
- XSS protection headers
- CSRF protection (in production setup)
- HTTPS support (with reverse proxy)
- Rate limiting (production)
- Secure headers (CORS, CSP, etc.)

---

## 📱 Browser Support

| Browser | Version | Status |
|---------|---------|--------|
| Chrome | Latest 2 | ✅ Supported |
| Firefox | Latest 2 | ✅ Supported |
| Safari | Latest 2 | ✅ Supported |
| Edge | Latest 2 | ✅ Supported |
| IE 11 | - | ❌ Not supported |

---

## 🆘 Troubleshooting

### Port 5000 Already in Use

**Error**: `Address already in use`

**Solution**:
```bash
# Find process
netstat -ano | findstr :5000

# Kill process (Windows)
taskkill /PID <PID> /F

# Kill process (macOS/Linux)
kill -9 <PID>
```

### Python Not Found

**Error**: `python: command not found`

**Solution**:
- Install Python from https://www.python.org/
- Add to PATH during installation
- Restart terminal after installation

### ModuleNotFoundError

**Error**: `No module named 'flask'`

**Solution**:
```bash
# Verify venv is activated
# Windows: (venv) should appear in prompt

# Reinstall dependencies
pip install -r requirements.txt
```

### S3 Connection Error

**Solution**:
1. Verify URL is correct
2. Check file is public
3. Test URL in browser
4. Check internet connection

---

## 📚 Next Steps

1. ✅ **Setup Complete** - App is running!
2. 📖 **Read** `README.md` for full documentation
3. 🔗 **Configure** AWS S3 for production
4. 🚀 **Deploy** using provided guides
5. 📊 **Monitor** using provided tools

---

## 📢 Support

- **Documentation**: See `README.md` and `SETUP_GUIDE.md`
- **API Reference**: See `API_DOCUMENTATION.md`
- **Issues**: Check troubleshooting section
- **Code**: Well-commented source files

---

## 🎉 You're All Set!

The Smart Portfolio Selector is ready to use. Go to **http://localhost:5000** and start matching candidates!

---

**Questions?** Check the documentation files or review the inline code comments.

**Ready to deploy?** Follow the instructions in `SETUP_GUIDE.md` for production deployment.
