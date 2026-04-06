import json
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)

def lambda_handler(event, context):
    """
    AWS Lambda handler function.
    Triggered by SQS events.
    """
    logger.info("Received event: %s", json.dumps(event))
    
    # Process SQS records
    for record in event.get('Records', []):
        try:
            body = record.get('body', '{}')
            message = json.loads(body)
            logger.info("Processing message: %s", message)
            
            # TODO: Implement your PDF to S3 logic here
            
        except Exception as e:
            logger.error("Error processing record: %s", str(e))
            raise e
            
    return {
        'statusCode': 200,
        'body': json.dumps('Successfully processed SQS messages')
    }
