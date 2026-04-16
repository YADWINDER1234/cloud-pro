# Smart Portfolio Selector - API Documentation

## Base URL

- **Development**: `http://localhost:5000`
- **Production**: `https://your-domain.com`

---

## Endpoints

### 1. GET `/` 

Serves the frontend HTML page.

**Method**: `GET`

**Description**: Returns the main application interface (index.html).

**Response**:
- **Status Code**: `200 OK`
- **Content-Type**: `text/html`
- **Body**: HTML page

**Example**:
```bash
curl http://localhost:5000/
```

---

### 2. POST `/match`

Finds the best matching candidate for a given job description.

**Method**: `POST`

**Description**: Analyzes a job description and returns the candidate with the highest skill match score.

**Request**:

**Headers**:
```
Content-Type: application/json
```

**Body** (JSON):
```json
{
  "job_description": "We are looking for a Python developer with SQL and Machine Learning experience. Must know TensorFlow and Pandas. Flask experience preferred."
}
```

**Response**:

**Status Code**: `200 OK`

**Content-Type**: `application/json`

**Body** (Success):
```json
{
  "name": "Alice Johnson",
  "score": 75.5,
  "skills": ["Python", "SQL", "Machine Learning", "TensorFlow", "Pandas"]
}
```

**Body** (Error):
```json
{
  "error": "Job description cannot be empty",
  "name": "N/A",
  "score": 0,
  "skills": []
}
```

**Status Codes**:
| Code | Meaning | Example |
|------|---------|---------|
| 200 | Success | Valid match found or error message returned |
| 400 | Bad Request | Empty job description |
| 500 | Server Error | S3 connection failed, processing error |

**Example Requests**:

**Using curl**:
```bash
# Basic POST request
curl -X POST http://localhost:5000/match \
  -H "Content-Type: application/json" \
  -d '{
    "job_description": "Python developer needed with SQL experience"
  }'
```

**Using Python**:
```python
import requests
import json

url = "http://localhost:5000/match"
payload = {
    "job_description": "We need a Python developer with SQL expertise"
}
headers = {"Content-Type": "application/json"}

response = requests.post(url, json=payload, headers=headers)
result = response.json()

print(f"Best Candidate: {result['name']}")
print(f"Match Score: {result['score']}%")
print(f"Matched Skills: {result['skills']}")
```

**Using JavaScript/Fetch**:
```javascript
const jobDescription = "Python developer with Machine Learning experience";

fetch('/match', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    job_description: jobDescription
  })
})
  .then(response => response.json())
  .then(data => {
    console.log('Best Candidate:', data.name);
    console.log('Score:', data.score);
    console.log('Skills:', data.skills);
  })
  .catch(error => console.error('Error:', error));
```

**Using JavaScript/jQuery**:
```javascript
$.ajax({
  type: 'POST',
  url: '/match',
  contentType: 'application/json',
  data: JSON.stringify({
    job_description: 'Python developer with SQL experience'
  }),
  success: function(data) {
    console.log('Match found:', data.name);
  },
  error: function(error) {
    console.error('Error:', error);
  }
});
```

**Using Postman**:
1. Set method to `POST`
2. Set URL to `http://localhost:5000/match`
3. Go to Headers tab, add:
   - Key: `Content-Type`
   - Value: `application/json`
4. Go to Body tab, select `raw` and `JSON`
5. Enter:
```json
{
  "job_description": "Senior Python developer with 5+ years experience in Machine Learning and AWS"
}
```
6. Click Send

---

## Response Format Details

### Success Response

```json
{
  "name": "Alice Johnson",           // Candidate name
  "score": 75.5,                    // Match percentage (0-100)
  "skills": [                       // Array of matched skills
    "Python",
    "SQL",
    "Machine Learning"
  ]
}
```

### Error Response

```json
{
  "error": "Error description",     // Error message
  "name": "N/A",                   // Always N/A for errors
  "score": 0,                      // Always 0 for errors
  "skills": []                     // Always empty for errors
}
```

### Possible Errors

| Error | Status | Cause | Solution |
|-------|--------|-------|----------|
| "Job description cannot be empty" | 400 | Empty input | Provide valid job description |
| "Could not extract meaningful skills" | 200 | No keywords in JD | Use more specific skills in JD |
| "Could not fetch resumes from S3" | 200 | S3 connection issue | Check S3 URL and permissions |
| "Server error: [details]" | 500 | Internal error | Check server logs |

---

## Rate Limiting (Production)

When implemented:
- **General API**: 10 requests per second
- **Match Endpoint**: 5 requests per second

---

## Data Format

### Job Description

**Type**: String
**Required**: Yes
**Max Length**: 5000 characters
**Example**: 
```
We are seeking a talented Python developer with strong experience in:
- Python 3.x programming
- SQL database design
- Machine Learning with TensorFlow
- AWS cloud services
- REST API development

Minimum 3 years experience required.
```

### Resume Data (S3 JSON)

**Format**: Array of candidate objects

**Structure**:
```json
[
  {
    "name": "String - Candidate full name",
    "skills": ["Array of strings - Technical skills"]
  }
]
```

**Example**:
```json
[
  {
    "name": "John Doe",
    "skills": ["Python", "SQL", "Machine Learning", "TensorFlow", "Flask"]
  },
  {
    "name": "Jane Smith",
    "skills": ["Java", "Spring Boot", "Microservices", "AWS", "Docker"]
  }
]
```

---

## Matching Algorithm

The matching algorithm works as follows:

1. **Extract Keywords**: Job description is converted to lowercase and split into words
2. **Filter Stop Words**: Common words (the, a, and, etc.) are removed
3. **Match Skills**: Each keyword is matched against candidate skills (case-insensitive)
4. **Calculate Score**: 
   ```
   score = (matched_skills_count / total_candidate_skills_count) × 100
   ```
5. **Select Best**: Candidate with highest score is returned

**Example**:
```
Job Description: "Python developer with SQL experience"

Keywords extracted: ["python", "developer", "sql", "experience"]
After filtering: ["python", "sql"]

Candidate 1 (Alice):
  Skills: ["Python", "SQL", "Machine Learning"]
  Matched: ["Python", "SQL"]
  Score: 2/3 × 100 = 66.67%

Candidate 2 (Bob):
  Skills: ["Java", "Spring Boot"]
  Matched: []
  Score: 0/2 × 100 = 0%

Result: Alice Johnson (66.67%)
```

---

## Performance Metrics

### Response Times (Expected)

| Scenario | Time | Notes |
|----------|------|-------|
| Simple match | 0.8-1.5s | Includes simulated delay for UX |
| Large job description | 1-2s | More keywords to process |
| S3 fetch | Variable | Network dependent |
| Local resumes | 0.8-1.0s | Faster, no network latency |

### Optimization Tips

- Use concise job descriptions
- Cache resume data locally
- Use AWS S3 CloudFront for CDN
- Implement pagination for large resume sets
- Use async processing for multiple requests

---

## CORS Configuration

For frontend on different domain:

```python
from flask_cors import CORS
app = Flask(__name__)
CORS(app)
```

---

## Webhook Integration (Optional Future Feature)

For integrating with external systems:

```
POST /match?webhook=https://example.com/callback

Request:
{
  "job_description": "...",
  "webhook_url": "https://example.com/callback"
}

Callback (async):
{
  "job_id": "uuid",
  "status": "completed",
  "result": {
    "name": "...",
    "score": 0,
    "skills": []
  }
}
```

---

## Testing Checklist

- [ ] Test with empty job description
- [ ] Test with very long job description (5000 chars)
- [ ] Test with special characters
- [ ] Test with multiple matches
- [ ] Test with no matches
- [ ] Test S3 connection failure
- [ ] Test with various HTTP methods (GET, PUT, DELETE)
- [ ] Test with missing Content-Type header
- [ ] Test with invalid JSON payload
- [ ] Test concurrent requests

---

## Common Test Cases

### Test Case 1: High Match

**Request**:
```json
{
  "job_description": "We need a Python developer with SQL and Machine Learning experience using TensorFlow and Pandas on Flask"
}
```

**Expected Result**: Alice Johnson with high score (>70%)

### Test Case 2: Low Match

**Request**:
```json
{
  "job_description": "Looking for a DevOps engineer with Kubernetes and Terraform expertise"
}
```

**Expected Result**: Low match scores across all candidates

### Test Case 3: No Match

**Request**:
```json
{
  "job_description": "The quick brown fox jumps over the lazy dog"
}
```

**Expected Result**: All scores 0%, or "No match found"

### Test Case 4: Multiple Keywords

**Request**:
```json
{
  "job_description": "Senior software engineer with C++ systems programming experience, Linux kernel knowledge, Git version control, and competitive programming background"
}
```

**Expected Result**: Frank Wilson (if skills match)

---

## Troubleshooting

### Issue: CORS Error
**Solution**: Ensure Flask-CORS is installed and configured

### Issue: 404 Not Found
**Solution**: Verify endpoint URL is correct (`/match` not `/Match` or `/MATCH`)

### Issue: Timeout
**Solution**: Check S3 connection, increase timeout values

### Issue: Invalid JSON
**Solution**: Ensure proper JSON formatting with double quotes

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | 2024 | Initial release |

---

## Support

- **GitHub Issues**: [Report bugs](https://github.com/yourorg/smart-portfolio-selector)
- **Email**: support@example.com
- **Documentation**: [Full docs](https://github.com/yourorg/smart-portfolio-selector/wiki)

---

**Last Updated**: 2024
**API Version**: 1.0
