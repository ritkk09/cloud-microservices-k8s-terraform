output "vpc_id" {
  description = "ID of the provisioned VPC"
  value       = aws_vpc.main.id
}

output "ec2_public_ip" {
  description = "Public IP address of the Docker-enabled EC2 host"
  value       = aws_instance.app_host.public_ip
}

output "artifacts_bucket_name" {
  description = "S3 bucket name for deployment artifacts"
  value       = aws_s3_bucket.artifacts.bucket
}
