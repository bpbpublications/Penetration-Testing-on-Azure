from kubernetes import client, config
def check_rbac_for_admin_roles():
    config.load_kube_config()
    rbac_api = client.RbacAuthorizationV1Api()
    roles = rbac_api.list_cluster_role()
    for role in roles.items:
        if role.rules:
            for rule in role.rules:
                if '*' in rule.resources:
                    print(f"[!] Cluster-admin privileges found in role: {role.metadata.name}")
# Usage
check_rbac_for_admin_roles()
