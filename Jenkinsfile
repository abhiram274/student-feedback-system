pipeline {
    agent any

    stages {

        stage('Clone Repository') {
            steps {
                echo '📥 Cloning repository...'
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                echo '🐳 Building Docker image...'
                sh 'docker build -t student-feedback-app:latest .'
            }
        }

        stage('Stop Old Container') {
            steps {
                echo '🛑 Stopping old container if running...'
                sh 'docker rm -f feedback-app || true'
            }
        }

        stage('Deploy with Ansible') {
            steps {
                echo '🚀 Deploying with Ansible...'
                sh 'ansible-playbook -i ansible/inventory ansible/deploy.yml'
            }
        }

    }

    post {
        success {
            echo '✅ Deployment successful! App running on port 5000.'
        }
        failure {
            echo '❌ Pipeline failed. Check logs above.'
        }
    }
}
