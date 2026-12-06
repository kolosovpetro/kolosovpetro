# DevOps

## 📚 Table of Contents

- [Delivery Engineering](#delivery-engineering)
    - [CI/CD and pipeline design](#cicd-and-pipeline-design)
    - [Builds, packages, and configuration](#builds-packages-and-configuration)
    - [Release and deployment strategies](#release-and-deployment-strategies)
- [Cloud Platforms and Infrastructure](#cloud-platforms-and-infrastructure)
    - [Terraform and infrastructure as code](#terraform-and-infrastructure-as-code)
    - [Azure compute and images](#azure-compute-and-images)
    - [Networking and connectivity](#networking-and-connectivity)
    - [Identity and secrets](#identity-and-secrets)
- [Containers and Kubernetes](#containers-and-kubernetes)
- [Security and Supply Chain](#security-and-supply-chain)
- [Reliability and Observability](#reliability-and-observability)
- [Configuration Management and Automation](#configuration-management-and-automation)
- [DevOps Knowledge and Tools](#devops-knowledge-and-tools)
- [Development Environments](#development-environments)
- [Other Projects](#other-projects)
- [Mathematics](#mathematics)

---

## Delivery Engineering

### CI/CD and pipeline design

- [Azure Pipelines best practices](https://github.com/kolosovpetro/azure-pipelines-best-practices)
- [Azure Pipelines templates](https://github.com/kolosovpetro/azure-pipelines-template)
- [Azure Pipelines container resources](https://github.com/kolosovpetro/azure-pipelines-container-resources)
- [Azure Pipelines Slack integration](https://github.com/kolosovpetro/azure-pipelines-slack-integration)
- [Azure Pipelines variable transfer between stages and jobs](https://github.com/kolosovpetro/azdo-variable-transfer-between-stages-and-jobs)
- [GitHub Actions and Azure DevOps SSH CI/CD playground](https://github.com/kolosovpetro/azdo-gha-ssh-cicd-playground)
- [AzCopy pipelines for Azure DevOps and GitHub Actions](https://github.com/kolosovpetro/azcopy-azdo-gha-yaml-pipelines)
- [Angular npm cache and IIS deployment pipeline](https://github.com/kolosovpetro/azure-pipelines-npm-cache-cicd-angular-iis-deploy)
- [Azure Pipelines npm cache](https://github.com/kolosovpetro/azdo-npm-cache)
- [Azure DevOps agent research](https://github.com/kolosovpetro/azdo-agent-research)
- [Azure DevOps provider for Terraform](https://github.com/kolosovpetro/azdo-provider-terraform)
- [Terraform Azure DevOps provider template](https://github.com/kolosovpetro/terraform-azdo-provider-template)

### Builds, packages, and configuration

- [Publish NuGet packages with GitHub Actions](https://github.com/kolosovpetro/gha-nuget-package-publish-github)
- [Publish NuGet artifacts with Azure DevOps](https://github.com/kolosovpetro/azdo-nuget-artifacts)
- [Web.config transformation library](https://github.com/kolosovpetro/WebConfigTransformCore)
- [JSON and XML configuration transformations](https://github.com/kolosovpetro/json-xml-config-transformations)

### Release and deployment strategies

- [Release flow proposal](https://github.com/kolosovpetro/release-flow-proposal)
- [Deploy legacy .NET Framework applications to IIS](https://github.com/kolosovpetro/azdo-legacy-net-framework-deployment-iis)
- [Deploy a legacy .NET Framework Movies API](https://github.com/kolosovpetro/legacy-net-framework-movies-api-azdo-deployments)
- [Deploy a .NET Core Movies API](https://github.com/kolosovpetro/movies-api-deployments-linux-iis-k8s-etc)
- [Blue/green deployment with Azure Load Balancer and VMs](https://github.com/kolosovpetro/blue-green-deployment-azure-load-balancer-vms-backend)
- [Blue/green deployment with Traffic Manager and VMs](https://github.com/kolosovpetro/blue-green-deployment-traffic-manager-vms-backend)
- [Blue/green deployment with Azure App Service](https://github.com/kolosovpetro/blue-green-deployment-azure-app-service) — GitHub Actions and Azure DevOps
- [Angular GitHub Pages and SSH/Nginx deployment examples](https://github.com/kolosovpetro/razumovsky.me)

## Cloud Platforms and Infrastructure

### Terraform and infrastructure as code

- [Terraform template](https://github.com/kolosovpetro/terraform-template)
- [Azure Linux VM with Terraform](https://github.com/kolosovpetro/azure-linux-vm-terraform)
- [Azure Windows VM with Terraform](https://github.com/kolosovpetro/azure-windows-vm-terraform)
- [AKS Terraform module](https://github.com/kolosovpetro/aks-module-terraform)
- [Cloudflare Terraform provider](https://github.com/kolosovpetro/cloudflare-terraform-provider)
- [Terraform custom script extensions and remote execution](https://github.com/kolosovpetro/terraform-custom-script-extensions-and-remote-exec)
- [Azure VM start/stop automation](https://github.com/kolosovpetro/azure-vm-start-stop-automation-terraform)
- [Azure App Gateway with VM backend](https://github.com/kolosovpetro/azure-app-gateway-vm-backend-terraform)
- [Azure App Gateway with PaaS backend](https://github.com/kolosovpetro/azure-app-gateway-paas-backend-terraform)
- [AKS private endpoint to ACR](https://github.com/kolosovpetro/aks-private-endpoint-to-acr-terraform)
- [Azure Firewall for self-hosted Azure DevOps agents](https://github.com/kolosovpetro/azure-firewall-for-selfhosted-azdo-agent)
- [Private SSH authentication for Azure DevOps Terraform modules](https://github.com/kolosovpetro/azdo-agent-terraform-private-module-ssh-auth)
- [Azure NAT Gateway for Azure DevOps agents](https://github.com/kolosovpetro/azure-nat-gateway-for-azdo-agent)
- [Azure Point-to-Site VPN](https://github.com/kolosovpetro/azure-p2s-vpn-terraform)

### Azure compute and images

- [Build Windows Server images for Azure with Packer](https://github.com/kolosovpetro/packer-windows-server-images-azure)
- [Build Linux Server images for Azure with Packer](https://github.com/kolosovpetro/packer-linux-server-images-azure)
- [Azure Ubuntu VM deployment guide](https://github.com/kolosovpetro/azure-ubuntu-vm-deploy-guide)

### Networking and connectivity

- [Private AKS with a bastion in the same VNet](https://github.com/kolosovpetro/private-aks-bastion-same-vnet)
- [Private AKS with a bastion in a peered VNet](https://github.com/kolosovpetro/private-aks-bastion-peered-vnet)
- [Azure private endpoint, VM, and SQL Server](https://github.com/kolosovpetro/azure-private-endpoint-vm-sql-server)
- [Azure Blob service endpoint from a VM](https://github.com/kolosovpetro/azure-service-endpoint-between-blob-and-vm)
- [Azure to DigitalOcean site-to-site VPN](https://github.com/kolosovpetro/azure-s2s-vpn-digital-ocean)
- [Private and public CIDR reference](https://github.com/kolosovpetro/private-public-cidr)
- [Manage Cloudflare DNS records with PowerShell](https://github.com/kolosovpetro/cloudflare-dns-records-management-powershell)

### Identity and secrets

- [Azure VM managed identity, RBAC, and Key Vault](https://github.com/kolosovpetro/azure-vm-managed-identity-rbac-keyvault)
- [AKS Key Vault integration with Secrets Store CSI](https://github.com/kolosovpetro/aks-keyvault-integration-csi)
- [AKS sealed secrets example](https://github.com/kolosovpetro/aks-sealed-secrets-example)
- [AKS ingress TLS certificates from Key Vault](https://github.com/kolosovpetro/aks-nginx-ingress-tls-certs-in-keyvault-akv2k8s)
- [Active Directory authentication with ASP.NET Core and JWT](https://github.com/kolosovpetro/active-directory-asp-net-core-jwt-auth)
- [Secure .NET with Azure OIDC](https://github.com/kolosovpetro/net-core-secure-azure-oidc)

## Containers and Kubernetes

- [Install Docker with Ansible](https://github.com/kolosovpetro/docker-install-ansible)
- [FluxCD repository](https://github.com/kolosovpetro/fluxcd-repository)
- [Install FluxCD operator with Ansible](https://github.com/kolosovpetro/fluxcd-operator-install-ansible)
- [AKS NGINX ingress with cert-manager](https://github.com/kolosovpetro/aks-nginx-ingress-with-tls-certmanager)
- [AKS Application Gateway ingress with TLS and Key Vault](https://github.com/kolosovpetro/aks-app-gateway-ingress-tls-akv2k8s)
- [Kubernetes resource allocation](https://github.com/kolosovpetro/kube-resource-allocation)
- [Helm dictionary](https://github.com/kolosovpetro/helm-dictionary)
- [Build a Kubernetes cluster from scratch](https://github.com/kolosovpetro/manual-kubernetes-cluster-from-scratch)

## Security and Supply Chain

- [SonarCloud with GitHub Actions guide](https://github.com/kolosovpetro/sonarcloud-github-actions-guide)
- [SonarCloud in Azure DevOps CI/CD](https://github.com/kolosovpetro/sonarcloud-azure-devops-cicd)
- [Trivy CVE scanning in Azure DevOps](https://github.com/kolosovpetro/trivy-cve-scan-azure-devops-cicd)
- [Snyk security scanning in Azure DevOps](https://github.com/kolosovpetro/snyk-security-scan-azure-devops-cicd)
- [RSA encryption explained](https://github.com/kolosovpetro/rsa-encryption-explained)
- OWASP ZAP pipeline example: [Azure Pipelines scan](https://github.com/kolosovpetro/movies-api-deployments-linux-iis-k8s-etc/blob/master/azure-pipelines/azdo-owasp-scan.yml)

## Reliability and Observability

- [Prometheus and Grafana stack](https://github.com/kolosovpetro/prometheus-grafana-stack)
- [ELK and Filebeat integration with AKS](https://github.com/kolosovpetro/elk-filebeat-aks-integration)

## Configuration Management and Automation

- [Ansible playground](https://github.com/kolosovpetro/ansible-playground)
- [Dynamic Azure inventory for Ansible](https://github.com/kolosovpetro/ansible-dynamic-inventory-for-azure)

## DevOps Knowledge and Tools

- [DevOps hub](https://github.com/kolosovpetro/devops-hub)
- [DevOps book](https://github.com/kolosovpetro/devops-book)
- [DevOps AI skills](https://github.com/kolosovpetro/devops-ai-skills)
- [CLI commands library](https://github.com/kolosovpetro/cli-commands-library)
- [Training days](https://github.com/kolosovpetro/trainingdays)

### Documentation and references

- [Docker CMD vs ENTRYPOINT](https://github.com/kolosovpetro/DevOpsBook/blob/main/markdown/docker/cmd_vs_entrypoint.md)
- [LaTeX templates](https://github.com/kolosovpetro/github-latex-template), [Russian LaTeX template](https://github.com/kolosovpetro/latex-russian-template), [Beamer template](https://github.com/kolosovpetro/latex-beamer-template)

## Development Environments

- [Python development setup for VS Code](https://github.com/kolosovpetro/python-setup-vscode)
- [Python roadmap](https://github.com/kolosovpetro/python-roadmap)
- [Python template](https://github.com/kolosovpetro/python-template)
- [Python learning](https://github.com/kolosovpetro/python-learn)
- [WSL configuration](https://github.com/kolosovpetro/wsl-configuration)
- [Windows workspace](https://github.com/kolosovpetro/WindowsWorkspace)

## Other Projects

- [Cars Island project](https://github.com/kolosovpetro/CarsIslandProject)
- [DevOps CV](https://github.com/kolosovpetro/petro-kolosov-devops-cv)
- [YouTube downloads](https://github.com/kolosovpetro/Youtube_Downloads)
- [OSDS projects list](https://github.com/kolosovpetro/osds-projects)
- [Verify encoding](https://github.com/kolosovpetro/VerifyEncoding)

---

# Mathematics

## Sums of Powers

- [Sums of Powers of Integers: A Complete Framework for Closed Formulas (Jun 4, 2026)](https://github.com/kolosovpetro/SumsOfPowersACompleteFrameworkForClosedForms)
- [Sums of Powers via Central Finite Differences and Newton's Formula (Jan 3, 2026)](https://github.com/kolosovpetro/SumsOfPowersViaCentralFiniteDifferencesAndNewtonFormula)
- [Sums of Powers via Backward Finite Differences and Newton's Formula (Jan 1, 2026)](https://github.com/kolosovpetro/SumsOfPowersViaBackwardFiniteDifferencesAndNewtonFormula)
- [Newton's Interpolation Formula and Sums of Powers (Dec 24, 2025)](https://github.com/kolosovpetro/NewtonsInterpolationFormulaAndSumsOfPowers)
- [Faulhaber's coefficients: Examples (2025)](https://github.com/kolosovpetro/faulhabers-coefficients-examples)
- [Central factorial numbers: References (2025)](https://github.com/kolosovpetro/CentralFactorialNumbersReferences)

## Research

- [Unexpected polynomial identities arising from a classical interpolation problem (2025)](https://github.com/kolosovpetro/unexpected-polynomial-identities-classical-interpolation)
- [MinimalGoldbachPairsInPrimesCounting](https://github.com/kolosovpetro/MinimalGoldbachPairsInPrimesCounting) &mdash; Counting `minimal Goldbach pairs` in the set of `prime numbers`
- [AnEfficientMethodOfSplineApproximation](https://github.com/kolosovpetro/AnEfficientMethodOfSplineApproximation) &mdash; An efficient method for `spline approximation`
- [UnexpectedPolynomialIdentity](https://github.com/kolosovpetro/UnexpectedPolynomialIdentity) &mdash; Discovery of an `unexpected identity` involving `polynomials`
- [DiscussionOnCoefficientsOfOddPolynomialIdentity](https://github.com/kolosovpetro/DiscussionOnCoefficientsOfOddPolynomialIdentity) &mdash; Discussion about coefficients in odd polynomial identity
- [ACuriosityAboutPolynomialInterpolation](https://github.com/kolosovpetro/ACuriosityAboutPolynomialInterpolation) &mdash; A curiosity related to `polynomial interpolation`
- [OddPowerIdentityViaMultiplicationOfCertainMatrices](https://github.com/kolosovpetro/OddPowerIdentityViaMultiplicationOfCertainMatrices) &mdash; `Odd power identity` derived via `matrix multiplication`
- [ANovelProofOfPowerRuleInCalculus](https://github.com/kolosovpetro/ANovelProofOfPowerRuleInCalculus) &mdash; A novel proof of the `power rule` in `calculus`
- [PolynomialIdentitiesInvolvingCentralFactorialNumbers](https://github.com/kolosovpetro/PolynomialIdentitiesInvolvingCentralFactorialNumbers) &mdash; `Polynomial identities` involving `central factorial numbers`
- [RowSumsConjectureInRascalTriangle](https://github.com/kolosovpetro/RowSumsConjectureInRascalTriangle) &mdash; A conjecture about `row sums` in the `Rascal triangle`
- [IdentitiesInRascalTriangle](https://github.com/kolosovpetro/IdentitiesInRascalTriangle) &mdash; Various `identities` discovered in the `Rascal triangle`
- [HistoryAndOverviewOfPolynomialP](https://github.com/kolosovpetro/HistoryAndOverviewOfPolynomialP) &mdash; A historical and structural overview of `Polynomial P`
- [FindingTheDerivativeOfPolynomialsViaDoubleLimit](https://github.com/kolosovpetro/FindingTheDerivativeOfPolynomialsViaDoubleLimit) &mdash; Finding polynomial derivatives using a `double limit` approach
- [PolynomialIdentityInvolvingBTandFaulhaber](https://github.com/kolosovpetro/PolynomialIdentityInvolvingBTandFaulhaber) &mdash; A `polynomial identity` involving `Bernoulli triangles` and `Faulhaber's formula`
- [AnotherApproachToGetDerivativeOfOddPower](https://github.com/kolosovpetro/AnotherApproachToGetDerivativeOfOddPower) &mdash; An alternative method for deriving `odd power` functions
- [AStudyOnDynamicEquations](https://github.com/kolosovpetro/AStudyOnDynamicEquations) &mdash; A study focused on `dynamic equations` and their behavior
- [OnTheBinomialTheoremAndDiscreteConvolution](https://github.com/kolosovpetro/OnTheBinomialTheoremAndDiscreteConvolution) &mdash; Relation between the `binomial theorem` and `discrete convolution`
- [PolynomialIdentitiesInvolvingPascalsTriangleRows](https://github.com/kolosovpetro/PolynomialIdentitiesInvolvingPascalsTriangleRows) &mdash; `Polynomial identities` derived from `Pascal's triangle` rows
- [OnTheBertrandsPostulate](https://github.com/kolosovpetro/OnTheBertrandsPostulate) &mdash; Insights and exploration of `Bertrand's Postulate`
- [RSAEncryptionExplained](https://github.com/kolosovpetro/RSAEncryptionExplained) &mdash; Explanation and implementation of `RSA encryption`
- [DiffieHellmanKeyExchange](https://github.com/kolosovpetro/DiffieHellmanKeyExchange) &mdash; Practical explanation of the `Diffie–Hellman key exchange`
- [PlotsOfClosedForms](https://github.com/kolosovpetro/PlotsOfClosedForms) &mdash; Closed forms of polynomials
- [Math.Shared](https://github.com/kolosovpetro/Math.Shared) &mdash; Shared repository
- [MathWritingCheatSheet](https://github.com/kolosovpetro/MathWritingCheatSheet) &mdash; Auxiliary
