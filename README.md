# Smart Portfolio Selector

A full-stack web application that intelligently matches job descriptions with the best candidate portfolios/resumes stored on AWS S3.

## 🎯 Features

- **Modern, Responsive UI** with dark theme
- **Real-time Candidate Matching** using intelligent algorithms
- **AWS S3 Integration** for secure resume storage
- **AJAX-based Form Submission** with no page reload
- **Loading Animations** and dynamic result display
- **Matched Skills Highlighting** with visual badges
- **Responsive Design** for mobile, tablet, and desktop
- **Accessibility Features** including ARIA labels and keyboard navigation

## 📋 Project Structure

```
Smart Portfolio Selector/
├── app.py                 # Flask backend application
├── requirements.txt       # Python dependencies
├── sample_resumes.json    # Sample resume data for testing
├── README.md             # This file
├── templates/
│   └── index.html        # Frontend HTML template
└── static/
    ├── style.css         # CSS styling (dark theme)
    └── script.js         # JavaScript frontend logic
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- AWS S3 account (optional, for production deployment)
- Git

### Step 1: Clone/Setup Project

```bash
# Navigate to project directory
cd "Cloud Project"
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Resume Data Source

**Option A: Use Local Sample Data**

Edit `app.py` and use the sample_resumes.json file locally:

```python
# In app.py, modify the fetch_resumes_from_s3 function
def fetch_resumes_from_s3() -> List[Dict]:
    try:
        # For local testing, read from file instead of S3
        with open('sample_resumes.json', 'r') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading resumes: {e}")
        return []
```

**Option B: Use AWS S3**

1. Upload `sample_resumes.json` to your AWS S3 bucket
2. Make the object publicly readable or configure appropriate access
3. Update the `S3_RESUMES_URL` in `app.py`:

```python
S3_RESUMES_URL = "https://your-bucket-name.s3.amazonaws.com/resumes.json"
```

### Step 5: Run the Application

```bash
python app.py
```

The application will be available at: **http://localhost:5000**

## 📖 Usage

1. **Enter Job Description**: Paste or type the job description in the textarea
2. **Click "Find Best Candidate"**: The backend will analyze the JD and resumes
3. **View Results**: See the best matching candidate with:
   - Candidate name
   - Match score (percentage)
   - List of matched skills
   - Visual progress bar and skill badges

## 🔧 API Endpoints

### GET `/`

Serves the frontend HTML page.

**Response**: HTML page

### POST `/match`

Processes job description and returns the best matching candidate.

**Request Body**:
```json
{
  "job_description": "We are looking for a Python developer with SQL and Machine Learning experience..."
}
```

**Response**:
```json
{
  "name": "Alice Johnson",
  "score": 75.5,
  "skills": ["Python", "SQL", "Machine Learning"]
}
```

**Error Response**:
```json
{
  "error": "Error message",
  "name": "N/A",
  "score": 0,
  "skills": []
}
```

## 🧠 Matching Algorithm

The matching algorithm works as follows:

1. **Extract Keywords**: Convert job description to lowercase and extract meaningful words
2. **Filter Stop Words**: Remove common words (the, a, and, etc.)
3. **Compare Skills**: Match extracted keywords with candidate's listed skills
4. **Calculate Score**: 
   ```
   score = (matched_skills / total_candidate_skills) * 100
   ```
5. **Select Winner**: Return candidate with highest score

## 📊 Resume Data Format

Resumes should be stored in JSON format:

```json
[
  {
    "name": "Student Name",
    "skills": ["Python", "SQL", "Machine Learning"]
  },
  {
    "name": "Student Name 2",
    "skills": ["Java", "Spring Boot", "REST API"]
  }
]
```

## 🎨 UI Features

- **Dark Theme**: Professional dark mode with gradient backgrounds
- **Responsive Design**: Works perfectly on desktop, tablet, and mobile
- **Loading Animation**: Smooth spinner while processing
- **Skill Badges**: Colorful tags for matched skills
- **Progress Bar**: Animated match score visualization
- **Error Handling**: Clear error messages for various scenarios

## 🌐 Deployment

### AWS EC2 Deployment

1. **Launch an EC2 Instance** (Ubuntu 20.04 LTS recommended)

2. **Connect and Install Dependencies**:
```bash
sudo apt update
sudo apt install python3.9 python3-pip python3-venv git
```

3. **Clone Your Repository**:
```bash
git clone <your-repo-url>
cd "Cloud Project"
```

4. **Setup Virtual Environment**:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

5. **Run with Gunicorn** (Production):
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

6. **Setup Nginx** (Reverse Proxy):
```bash
sudo apt install nginx
# Configure nginx to forward requests to gunicorn on port 8000
```

7. **Enable HTTPS** with Let's Encrypt:
```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot certonly --nginx -d yourdomain.com
```

### AWS S3 for Resume Storage

1. Create an S3 bucket
2. Upload `sample_resumes.json`
3. Set appropriate permissions:
   - Public Read (for simplicity) OR
   - Use IAM roles for EC2 instance access
4. Update `S3_RESUMES_URL` in `app.py`

### Docker Deployment

**Dockerfile**:
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:8000", "app:app"]
```

**Build and Run**:
```bash
docker build -t smart-portfolio-selector .
docker run -p 8000:8000 smart-portfolio-selector
```

## 🔒 Security Considerations

1. **Environment Variables**: Store S3 URLs and secrets in `.env` file
2. **Input Validation**: All user inputs are validated on backend
3. **HTTPS**: Always use HTTPS in production
4. **CORS**: Configure Flask-CORS if frontend is on different domain
5. **Rate Limiting**: Implement request rate limiting for production
6. **AWS Credentials**: Use IAM roles instead of hardcoded credentials

## 🐛 Troubleshooting

### Application won't start
- Ensure Python 3.8+ is installed
- Check if port 5000 is available
- Verify all dependencies are installed: `pip list`

### Can't fetch resumes from S3
- Verify S3 URL is correct and accessible
- Check S3 object permissions (public or IAM access)
- Review network/firewall rules

### Matching scores are low
- Ensure resume skills match keywords in job descriptions
- Check skill name spelling and formatting
- Review the matching algorithm logic in `app.py`

### Frontend not loading
- Clear browser cache
- Check Flask is running without errors
- Verify `templates/index.html` exists
- Open browser console (F12) to check for JavaScript errors

## 📈 Performance Optimization

- **Caching**: Implement Redis caching for resume data
- **Async Processing**: Use Celery for long-running tasks
- **Database**: Use PostgreSQL to store resumes instead of S3 for faster access
- **Minification**: Minify CSS and JavaScript for production
- **CDN**: Serve static files from CloudFront or similar CDN

## 🧪 Testing

Run the application locally and test with sample data:

```bash
# Terminal 1: Start the server
python app.py

# Terminal 2 or in browser
# Visit http://localhost:5000
# Paste sample job description
# Click "Find Best Candidate"
```

Sample Job Description for Testing:
```
We are looking for a Python developer with experience in SQL and Machine Learning. 
Candidates should have knowledge of TensorFlow and Pandas. 
Flask or Django experience is a plus. 
AWS knowledge is highly preferred. 
Minimum 3 years of experience required.
```

## 📝 License

This project is provided as-is for educational purposes.

## 🤝 Contributing

Feel free to fork and submit pull requests for improvements.

## 📧 Support

For issues or questions, please check the troubleshooting section above.

## 🗂️ Additional Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [AWS S3 Documentation](https://docs.aws.amazon.com/s3/)
- [Python Requests Library](https://requests.readthedocs.io/)
- [JavaScript Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)

---

**Smart Portfolio Selector** - Intelligent candidate matching powered by Flask and AWS
