pipeline {
    agent any

    environment {
        EC2_HOST = '16.4.38.197'
        EC2_USER = 'ubuntu'
        DEPLOY_DIR = '/opt/linux-server-monitoring/linux-server-monitoring'
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/thilipkumar-dev/linux-server-monitoring.git'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat 'python -m pip install -r requirements.txt'
                bat 'python -m pip install pytest'
            }
        }

        stage('Run Python Tests') {
            steps {
                bat 'python -m pytest tests/ -v'
            }
        }

        stage('Deploy to AWS EC2') {
            steps {
                echo 'Deployment configuration will be added next.'
            }
        }
    }

    post {
        success {
            echo 'Linux Server Monitoring CI completed successfully!'
        }
        failure {
            echo 'Pipeline failed. Check the console output.'
        }
    }
}
