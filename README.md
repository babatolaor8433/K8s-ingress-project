Kubernetes Ingress & Routing Stack (k8s-ingress-routing-stack)

A declarative Kubernetes configuration project demonstrating HTTP/HTTPS traffic routing, service exposure, and path-based routing using an Ingress controller and the ingress-stack.yaml manifest.

🛠️ Tech Stack

• Container Orchestration: Kubernetes (kubectl)
• Networking & Traffic Management: Kubernetes Ingress, Services (ClusterIP / NodePort), Ingress Controller (e.g., NGINX)
• Configuration Format: YAML
• Environment: Linux / macOS local or cloud cluster

📁 Project Structure

ASCII
k8s-ingress-routing-stack/
├── ingress-stack.yaml   # Ingress rules, backend services, and deployment resources
├── .gitignore           # Excludes local OS metadata and temporary files
└── README.md            # Project documentation and deployment guide
Use code with caution.

✅ Prerequisites

Before deploying this stack, ensure you have:
• A running Kubernetes cluster (e.g., Minikube, Kind, Docker Desktop, or EKS)
• kubectl installed and configured to connect to your cluster
• An active Ingress Controller (such as NGINX Ingress Controller) installed in your cluster
• Local /etc/hosts configured if routing via custom local hostnames

🚀 Getting Started


1. Clone the Repository

bash
git clone https://github.com/YOUR-USERNAME/k8s-ingress-routing-stack.git
cd k8s-ingress-routing-stack
Use code with caution.

2. Apply the Ingress Stack Manifest

bash
kubectl apply -f ingress-stack.yaml
Use code with caution.

3. Verify Deployments, Services & Ingress

bash
# Check running pods
kubectl get pods

# Check services
kubectl get svc

# Check Ingress routing rules and assigned address
kubectl get ingress
Use code with caution.

4. Test Traffic Routing

Once the Ingress resource displays an ADDRESS (or once your local /etc/hosts maps your configured domain to the cluster IP), test the endpoint:
bash
curl -I http://<YOUR-CONFIGURED-HOST>
Use code with caution.

🧹 Cleanup

Remove all resources created by the manifest when finished:
bash
kubectl delete -f ingress-stack.yaml
Use code with caution.

👤 Author

• Olusegun Richard Babatola – GitHub