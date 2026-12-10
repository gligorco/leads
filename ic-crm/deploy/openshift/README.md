# OpenShift deployment artifacts

Reserved for future Deployment/Service/Route/ConfigMap/Secret manifests. No cluster
resources are deployed by IC-CRM-001. Use a Secret for `DJANGO_SECRET_KEY` and DB
credentials; do not put credentials in manifests committed to Git.

The image listens on 8080 and supports arbitrary OpenShift UIDs when assigned
supplemental group 0 (standard restricted SCC behavior): application files are
owned by root-group and group-writable. It does not request privileged mode,
root execution, or a custom SCC.
