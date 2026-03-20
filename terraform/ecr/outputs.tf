output "product_api_repository_url" {
  value = aws_ecr_repository.product_api.repository_url
}

output "order_api_repository_url" {
  value = aws_ecr_repository.order_api.repository_url
}

output "worker_repository_url" {
  value = aws_ecr_repository.worker.repository_url
}