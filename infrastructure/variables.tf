variable "namespace" {
  description = "Kubernetes namespace for the project"
  type        = string
  default     = "mlops-project"
}
variable "replicas" {
  description = "Number of application replicas"
  type        = number
  default     = 3
}
