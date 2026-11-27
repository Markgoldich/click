pipeline {
    agent any

    stages {
        stage('Install dependencies') {
            steps {
                sh 'python3 -m venv .venv'
                sh '.venv/bin/pip install -e .'
                sh '.venv/bin/pip install pytest'
            }
        }

        stage('Testing') {
            steps {
                sh '.venv/bin/python -m pytest tests/test_lab.py -v'
            }
        }

        stage('SonarQube Analysis') {
            steps {
                withSonarQubeEnv('SonarQube') {
                    withCredentials([string(credentialsId: 'sonar-token', variable: 'SONAR_TOKEN')]) {
                        sh '/opt/sonar-scanner/bin/sonar-scanner'
                    }
                }
            }
        }
    }
}
