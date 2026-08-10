console.log("DeployTest frontend loaded successfully.");

fetch("/health")
    .then(response => response.json())
    .then(data => console.log("Health check:", data))
    .catch(error => console.error("Health check failed:", error));
