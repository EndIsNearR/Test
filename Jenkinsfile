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
                sh '''
                    # Create a virtual environment if it doesn't exist
                    python3 -m venv venv
                    
                    # Install dependencies inside the virtual environment
                    ./venv/bin/pip install -r requirements.txt || ./venv/bin/pip install flask
                '''
            }
        }
        stage('Run Flask App') {
            steps {
                // Use the python executable from the venv to run the app
                sh 'nohup ./venv/bin/python app.py > flask.log 2>&1 &'
            }
        }
    }
}