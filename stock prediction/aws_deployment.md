# AWS Deployment Guide

## Architecture Overview
- **EC2**: Host the Flask application
- **RDS**: PostgreSQL database for user data
- **S3**: Static file storage
- **CloudFront**: CDN for static assets
- **Application Load Balancer**: Traffic distribution
- **Route 53**: DNS management

## Step 1: Set up RDS Database

```bash
# Create RDS PostgreSQL instance
aws rds create-db-instance \
    --db-instance-identifier stock-prediction-db \
    --db-instance-class db.t3.micro \
    --engine postgres \
    --master-username admin \
    --master-user-password YourSecurePassword123 \
    --allocated-storage 20 \
    --vpc-security-group-ids sg-xxxxxxxxx
```

## Step 2: Launch EC2 Instance

```bash
# Launch EC2 instance
aws ec2 run-instances \
    --image-id ami-0c02fb55956c7d316 \
    --count 1 \
    --instance-type t3.micro \
    --key-name your-key-pair \
    --security-group-ids sg-xxxxxxxxx \
    --user-data file://user-data.sh
```

## Step 3: User Data Script (user-data.sh)

```bash
#!/bin/bash
yum update -y
yum install -y python3 python3-pip git

# Clone your repository
git clone https://github.com/yourusername/stock-prediction.git
cd stock-prediction

# Install dependencies
pip3 install -r requirements.txt

# Set environment variables
export SECRET_KEY="your-production-secret-key"
export DATABASE_URL="postgresql://admin:password@your-rds-endpoint:5432/stockdb"

# Start the application
gunicorn --bind 0.0.0.0:8000 app:app
```

## Step 4: Application Load Balancer

```bash
# Create Application Load Balancer
aws elbv2 create-load-balancer \
    --name stock-prediction-alb \
    --subnets subnet-xxxxxxxxx subnet-yyyyyyyyy \
    --security-groups sg-xxxxxxxxx
```

## Step 5: Auto Scaling Group

```bash
# Create Launch Template
aws ec2 create-launch-template \
    --launch-template-name stock-prediction-template \
    --launch-template-data '{
        "ImageId": "ami-0c02fb55956c7d316",
        "InstanceType": "t3.micro",
        "KeyName": "your-key-pair",
        "SecurityGroupIds": ["sg-xxxxxxxxx"],
        "UserData": "base64-encoded-user-data"
    }'

# Create Auto Scaling Group
aws autoscaling create-auto-scaling-group \
    --auto-scaling-group-name stock-prediction-asg \
    --launch-template LaunchTemplateName=stock-prediction-template,Version=1 \
    --min-size 1 \
    --max-size 3 \
    --desired-capacity 2 \
    --target-group-arns arn:aws:elasticloadbalancing:region:account:targetgroup/name \
    --vpc-zone-identifier "subnet-xxxxxxxxx,subnet-yyyyyyyyy"
```

## Step 6: Environment Variables

Set these environment variables on your EC2 instances:

```bash
export SECRET_KEY="your-super-secret-production-key"
export DATABASE_URL="postgresql://username:password@rds-endpoint:5432/dbname"
export FLASK_ENV="production"
```

## Step 7: Security Groups

### Web Server Security Group
- Inbound: HTTP (80), HTTPS (443), SSH (22)
- Outbound: All traffic

### Database Security Group
- Inbound: PostgreSQL (5432) from Web Server SG only
- Outbound: None

## Step 8: SSL Certificate

```bash
# Request SSL certificate
aws acm request-certificate \
    --domain-name yourdomain.com \
    --validation-method DNS
```

## Step 9: CloudFront Distribution

```bash
# Create CloudFront distribution for static assets
aws cloudfront create-distribution \
    --distribution-config file://cloudfront-config.json
```

## Step 10: Database Migration

Update your app.py to use PostgreSQL:

```python
import psycopg2
from urllib.parse import urlparse

def get_db_connection():
    url = urlparse(os.environ.get('DATABASE_URL'))
    conn = psycopg2.connect(
        database=url.path[1:],
        user=url.username,
        password=url.password,
        host=url.hostname,
        port=url.port
    )
    return conn
```

## Cost Optimization Tips

1. **Use t3.micro instances** for development (free tier eligible)
2. **Enable Auto Scaling** to handle traffic spikes
3. **Use CloudFront** to reduce bandwidth costs
4. **Set up CloudWatch alarms** for cost monitoring
5. **Use Reserved Instances** for production workloads

## Monitoring and Logging

```bash
# Install CloudWatch agent
wget https://s3.amazonaws.com/amazoncloudwatch-agent/amazon_linux/amd64/latest/amazon-cloudwatch-agent.rpm
sudo rpm -U ./amazon-cloudwatch-agent.rpm
```

## Backup Strategy

1. **RDS Automated Backups**: Enable with 7-day retention
2. **Application Code**: Store in S3 with versioning
3. **Database Snapshots**: Weekly manual snapshots

## Security Best Practices

1. **Use IAM roles** instead of access keys
2. **Enable VPC Flow Logs**
3. **Use AWS WAF** for application protection
4. **Enable GuardDuty** for threat detection
5. **Regular security updates** via Systems Manager

## Estimated Monthly Costs

- EC2 t3.micro (2 instances): ~$17
- RDS db.t3.micro: ~$13
- Application Load Balancer: ~$16
- Data transfer: ~$5-10
- **Total: ~$51-56/month**