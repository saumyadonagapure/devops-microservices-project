pipeline {
    agent any

    stages {

        stage('Deploy with Compose') {
            steps {
                bat '''
                cd /d D:\\DEVOPS
                docker-compose down
                docker-compose up -d --build
                '''
            }
        }

    }
}