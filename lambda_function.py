import boto3
from datetime import datetime, timedelta, timezone

cloudwatch = boto3.client('cloudwatch')
sns = boto3.client('sns')

SNS_TOPIC_ARN = 'arn:aws:sns:ap-south-1:YOUR_ACCOUNT_ID:cost-alert-topic'
FUNCTION_NAME = 'cost-monitor-function'

def lambda_handler(event, context):

    end_time = datetime.now(timezone.utc)
    start_time = end_time - timedelta(minutes=5)

    response = cloudwatch.get_metric_statistics(
        Namespace='AWS/Lambda',
        MetricName='Invocations',
        Dimensions=[
            {
                'Name': 'FunctionName',
                'Value': FUNCTION_NAME
            },
        ],
        StartTime=start_time,
        EndTime=end_time,
        Period=300,
        Statistics=['Sum']
    )

    datapoints = response['Datapoints']

    if datapoints:
        invocations = datapoints[0]['Sum']
        
        if invocations > 1:
            message = f"High Lambda usage detected: {invocations} invocations in last 5 minutes."
            
            sns.publish(
                TopicArn=SNS_TOPIC_ARN,
                Message=message,
                Subject='AWS Smart Cost Alert'
            )

    return {
        'statusCode': 200,
        'body': 'Execution completed'
    }
