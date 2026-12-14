# Cats vs Dogs on Kubernetes: DevOps End-Semester Lab (MCA523-5)

Register number: 2547230

This repository holds the Kubernetes, Helm, CI/CD and monitoring work for the Cats vs Dogs voting app.

## Folders

- `app/` is the Cats vs Dogs app (Python, standard library only), with its `Dockerfile` and `tests/`.
- `k8s/` holds the Kubernetes manifests. Q1a: Namespace, Deployment and Service. Q1b: ConfigMap, Secret, Job and CronJob.
- `helm/catsdogs/` is the Helm chart (Q1b).
- `.github/workflows/cicd.yml` is the CI/CD pipeline (Q2a): Build, Test, Publish image, Deploy.
- `monitoring/` has the Prometheus, Alertmanager and Grafana configuration (Q2b).

## Links

- Repository: https://github.com/kuheli7/catsdogs-k8s-devops
- Pipeline runs: https://github.com/kuheli7/catsdogs-k8s-devops/actions

- Docker Hub image: https://hub.docker.com/r/kuheli7/catsdogs

## Credit

The app comes from the course reference repo
[git-docker-kubernetes-zero-to-hero](https://github.com/vellankikoti/git-docker-kubernetes-zero-to-hero) (MIT licence, see `app/LICENSE-upstream`).
