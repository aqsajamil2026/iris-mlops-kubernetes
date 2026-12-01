resource "kubernetes_namespace" "mlops" {
  metadata {
    name = var.namespace
  }
}
