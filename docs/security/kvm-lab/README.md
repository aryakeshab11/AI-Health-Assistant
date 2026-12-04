# Isolated KVM Lab for Defensive Security Testing

This folder contains a simple, defensive-only KVM setup for a local Ubuntu server lab. The intent is to isolate a honeypot and log-collection environment from production systems, with no route to internal or production networks.

Scope
- Host: Ubuntu server with KVM + libvirt
- Lab network: isolated NAT bridge (`lab-net`) with no route to production
- Honeypot VM: Cowrie SSH/Telnet trap
- Collector VM: filebeat/log ingestion or a simple local log forwarder
- Optional analysis VM: isolated artifact analysis only, never used on a production network

Goals
- Capture opportunistic attacker behavior for detection tuning
- Build a safe lab for authorized testing only
- Keep every VM isolated from production and personal networks

Key rules
- Never attach the honeypot VM to a production network.
- Never run live red-team or exploit tests against production systems.
- Use snapshots before any test and revert when finished.
- Keep logs and artifacts in a secured, isolated location.
- Treat all captured artifacts as suspicious until triaged in an isolated analysis VM.

Recommended topology
- Host: Ubuntu server running KVM/libvirt
- VM 1: honeypot1 (Cowrie)
- VM 2: collector1 (Filebeat / Fluentd / syslog)
- VM 3: analysis1 (optional, isolated sandbox)

Default lab network
- `lab-net` bridge: 192.168.100.0/24
- Host gateway: 192.168.100.1
- DHCP range: 192.168.100.100-192.168.100.200

Files in this folder
- `lab-network.xml`: libvirt network definition for the isolated lab bridge
- `user-data-honeypot.yaml`: cloud-init config for the honeypot VM
- `meta-data-honeypot.yaml`: cloud-init metadata for the honeypot VM
- `user-data-collector.yaml`: cloud-init config for the collector VM
- `meta-data-collector.yaml`: cloud-init metadata for the collector VM
- `cowrie-docker-compose.yml`: defensive-only Cowrie stack for the honeypot VM

Quick setup steps
1. Install KVM and libvirt on the host.
2. Create the `lab-net` network using the XML file.
3. Create the honeypot VM using the cloud-init files.
4. Create the collector VM using the collector cloud-init files.
5. Install and run Cowrie inside the honeypot VM.
6. Configure the collector VM to receive logs from the honeypot.
7. Snapshot the VMs before any live test.

Example commands
- Define the network:
  virsh net-define lab-network.xml
  virsh net-autostart lab-net
  virsh net-start lab-net

- Create a Honeypot VM with cloud-init:
  cloud-localds seed-honeypot.iso user-data-honeypot.yaml meta-data-honeypot.yaml
  virt-install --name honeypot1 --memory 2048 --vcpus 2 --disk /var/lib/libvirt/images/honeypot1.qcow2,size=16 \
    --disk seed-honeypot.iso,device=cdrom --network network=lab-net --import --os-type linux \
    --os-variant ubuntu22.04 --noautoconsole

- Create a Collector VM:
  cloud-localds seed-collector.iso user-data-collector.yaml meta-data-collector.yaml
  virt-install --name collector1 --memory 2048 --vcpus 2 --disk /var/lib/libvirt/images/collector1.qcow2,size=20 \
    --disk seed-collector.iso,device=cdrom --network network=lab-net --import --os-type linux \
    --os-variant ubuntu22.04 --noautoconsole

- Snapshot before a test:
  virsh snapshot-create-as honeypot1 before-lab-test "snapshot before live testing" --disk-only --atomic

- Revert after a test:
  virsh snapshot-revert honeypot1 before-lab-test

- View snapshots:
  virsh snapshot-list honeypot1

Host-level networking note
- Keep the lab network isolated from your main LAN.
- Use a dedicated host bridge or a separate logical/physical network if possible.
- Example safe pattern: a separate NIC or a host-only bridge with no route to production.

Operational recommendation
- Log everything into a collector VM and keep it separate from the honeypot VM.
- If you ever analyze suspicious binaries, do so only in the isolated analysis VM.
- Do not use the hypervisor host to analyze downloaded artifacts.

