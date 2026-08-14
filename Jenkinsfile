pipeline {
    agent any

    environment {
        IMAGE_NAME = 'proyecto-netdevops'
        IMAGE_TAG = 'ci'
    }

    stages {

        stage('Validar entorno') {
            steps {
                sh '''
                    python3 --version
                    git --version
                    docker --version
                '''
            }
        }

        stage('Pruebas unitarias') {
            steps {
                sh '''
                    python3 -m unittest tests/test_monitor.py -v
                '''
            }
        }

        stage('Validar Ansible') {
            steps {
                sh '''
                    cd ansible
                    ansible-playbook --syntax-check backup_router.yaml
                    ansible-playbook --syntax-check configurar_router.yaml
                '''
            }
        }

        stage('Construir imagen Docker') {
            steps {
                sh '''
                    docker build -t ${IMAGE_NAME}:${IMAGE_TAG} .
                '''
            }
        }

        stage('Validar usuario no root') {
            steps {
                sh '''
                    docker run --rm --entrypoint whoami ${IMAGE_NAME}:${IMAGE_TAG}
                '''
            }
        }

        stage('Prueba de contenedor') {
            steps {
                sh '''
                    docker run --rm ${IMAGE_NAME}:${IMAGE_TAG}
                '''
            }
        }
    }

    post {
        success {
            echo 'Pipeline NetDevOps ejecutado correctamente.'
        }

        failure {
            echo 'El pipeline fallo. Revisar la salida de consola.'
        }
    }
}