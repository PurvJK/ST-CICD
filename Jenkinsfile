pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Checking out project from GitHub'
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                echo 'Building Docker image'
                bat 'docker build -t st-cicd-test .'
            }
        }

        stage('Run Selenium Tests') {
            steps {
                echo 'Running Selenium tests inside Docker'
                bat 'docker run --rm st-cicd-test'
            }
        }
    }

    post {
        success {
            echo 'CI/CD Pipeline Result: SUCCESS'
        }

        failure {
            echo 'CI/CD Pipeline Result: FAILURE'
        }
    }
}