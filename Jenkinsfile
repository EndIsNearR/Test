pipeline {
    agent any
    stages {
        stage('Clone') {
            steps {
                checkout scm
            }
        }
        stage('Install dependencies') {
            steps {
                sh 'pip install -r requirements.txt || pip install flask'
            }
        }
        stage('Run Flask App') {
            steps {
                sh 'nohup python app.py &'
            }
        }
    }
}
