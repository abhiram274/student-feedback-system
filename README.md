# Student Feedback System
## DevOps Mini Project — CI/CD Pipeline

### Tech Stack
- **Frontend:** HTML, CSS
- **Backend:** Python Flask
- **Database:** SQLite
- **Containerization:** Docker
- **CI/CD:** Jenkins
- **Automation:** Ansible

---

## Pipeline Flow
```
Git Push → Jenkins → Docker Build → Ansible Deploy → App Running
```

---

## Setup Steps on AWS EC2

### 1. Clone this repo
```bash
git clone https://github.com/<your-username>/student-feedback-system.git
cd student-feedback-system
```

### 2. Build and run manually (test)
```bash
docker build -t student-feedback-app .
docker run -d -p 5000:5000 --name feedback-app student-feedback-app
```

Open: `http://<ec2-public-ip>:5000`

### 3. Jenkins Pipeline Setup
- Open Jenkins at `http://<ec2-public-ip>:8080`
- New Item → Pipeline
- Set GitHub repo URL
- Set Jenkinsfile as pipeline script
- Save → Build Now

### 4. Ansible Deploy
```bash
ansible-playbook -i ansible/inventory ansible/deploy.yml
```

---

## Access the App
```
http://<ec2-public-ip>:5000
```
"# student-feedback-system" 
