GROUND_TRUTH = {
    "Which virtual machines look oversized for their workload and could safely be moved to a smaller size to cut costs?":
        "VMs with utilization_score consistently below 30 and CPU utilization under 20% while incurring high total_cost are oversized and can be downsized.",

    "For each environment, which VM sizes are consistently underutilized over time and should be right-sized?":
        "In non-production environments, larger VM sizes show sustained low CPU and memory utilization indicating over-provisioning.",

    "Which machines are running 24x7 but have long periods of very low CPU and memory usage, and should be put on a schedule?":
        "VMs running continuously with CPU utilization below 5% for long durations are idle candidates for scheduling or shutdown.",

    "For each cost center, how many VMs could be safely shut down outside business hours, and what is the estimated monthly savings?":
        "Cost centers with multiple idle VMs outside business hours could shut down 15–25% of machines, saving significant monthly costs.",

    "In each region, which VMs are pushing high disk IOPS or network throughput and may be at risk of hitting performance limits?":
        "VMs with disk IOPS or network throughput consistently above 80% utilization are at risk of performance bottlenecks."
}
