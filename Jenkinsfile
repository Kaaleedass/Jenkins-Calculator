
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'GitHub source code checked out'
            }
        }

        stage('Python Version') {
            steps {
                bat 'python --version'
            }
        }

        stage('Install pytest') {
            steps {
                bat 'python -m pip install pytest'
            }
        }

        stage('Run Unit Tests') {
            steps {
                bat '''
                if not exist test-reports mkdir test-reports
                python -m pytest -v --junitxml=test-reports/results.xml
                '''
            }
        }

        stage('Publish Reports') {
            steps {
                junit 'test-reports/*.xml'
            }
        }

	stage('Docker Check') {
            steps {
                bat 'docker version'
            }
        }

        stage('Docker Build') {
            steps {
                bat 'docker build -t calculator-test:%BUILD_NUMBER% .'
            }
        }
    }

    post {
        success {
            echo 'All tests passed!'
        }
        failure {
            echo 'Pipeline failed!'
        }
    }
}
