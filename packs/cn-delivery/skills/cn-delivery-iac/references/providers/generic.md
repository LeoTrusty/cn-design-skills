# Generic (vendor-neutral)

Default when no IaC vendor is named.

- Desired state + promotion policy is the default prod path; clickops is break-glass.
- Without **remote state + drift detection**, "we use IaC" is not credible repeatability.
- Keep secrets out of state-as-source-of-truth; encrypt backends; link secrets-config.
- Tool nouns (Terraform/Pulumi/…) are provider mappings — options stay force-shaped.
