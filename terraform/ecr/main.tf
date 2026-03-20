terraform {
  required_version = ">= 1.5.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.37"
    }


  }

}
provider "aws" {
  region = var.aws_region
}

resource "aws_ecr_repository" "product_api" {
  name                 = "shopops-product-api"
  image_tag_mutability = "MUTABLE"
  image_scanning_configuration {
    scan_on_push = true
  }
  force_delete = true
  tags = {
    Project = "shopops-platform"
    Service = "product-api"
  }
}

resource "aws_ecr_repository" "order_api" {
  name                 = "shopops-order-api"
  image_tag_mutability = "MUTABLE"
  image_scanning_configuration {
    scan_on_push = true
  }
  force_delete = true
  tags = {
    Project = "shopops-platform"
    Service = "order-api"
  }
}

resource "aws_ecr_repository" "worker" {
  name                 = "shopops-worker"
  image_tag_mutability = "MUTABLE"
  image_scanning_configuration {
    scan_on_push = true
  }
  force_delete = true
  tags = {
    Project = "shopops-platform"
    Service = "worker"
  }
}