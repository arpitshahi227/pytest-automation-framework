pipeline {
    agent any

    environment {
        TEST_ENV = "${params.ENVIRONMENT}"
    }

    parameters {
        choice(
            name: 'ENVIRONMENT',
            choices: ['dev', 'staging', 'prod'],
            description: 'Select environment to run tests'
        )
        choice(
            name: 'TEST_SUITE',
            choices: ['smoke', 'regression', 'api', 'ui', 'all'],
            description: 'Select test suite to run'
        )
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup Environment') {
            steps {
                sh '''
                    python -m venv venv
                    source venv/bin/activate
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                script {
                    def testCommand = "pytest"

                    if (params.TEST_SUITE != 'all') {
                        testCommand += " -m ${params.TEST_SUITE}"
                    }

                    sh """
                        source venv/bin/activate
                        export TEST_ENV=${params.ENVIRONMENT}
                        ${testCommand}
                    """
                }
            }
        }

        stage('Generate Reports') {
            steps {
                publishHTML([
                    allowMissing: false,
                    alwaysLinkToLastBuild: true,
                    keepAll: true,
                    reportDir: 'reports',
                    reportFiles: 'report.html',
                    reportName: 'Test Report'
                ])

                junit 'reports/junit.xml'
            }
        }

        stage('Archive Screenshots') {
            when {
                failure()
            }
            steps {
                archiveArtifacts artifacts: 'screenshots/*.png', fingerprint: true
            }
        }
    }

    post {
        always {
            cleanWs()
        }
        failure {
            emailext (
                subject: "Test Execution Failed - ${env.JOB_NAME} - ${env.BUILD_NUMBER}",
                body: "Test execution failed. Check the build logs for details.",
                to: "team@company.com"
            )
        }
    }
}