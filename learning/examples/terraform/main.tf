terraform {
  required_version = ">= 1.4.0"
}

variable "greeting" {
  type    = string
  default = "hello-devops"
}

resource "terraform_data" "demo" {
  input = var.greeting
}

output "greeting" {
  value = terraform_data.demo.output
}
