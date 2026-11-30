"""
Generate 300-DPI Cloud-Native DevOps Architecture Diagram.
Output: images/architecture_diagram.png
"""

from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

BASE_DIR = Path(__file__).resolve().parent
OUT_PATH = BASE_DIR / "images" / "architecture_diagram.png"
OUT_PATH.parent.mkdir(parents=True, exist_ok=True)


def draw_stage(ax, x, y, w, h, badge, heading, lines, footer, accent, tint):
    shadow = FancyBboxPatch(
        (x + 0.06, y - 0.06), w, h,
        boxstyle="round,pad=0.08,rounding_size=0.18",
        facecolor="#CBD5E1", edgecolor="none", alpha=0.45, zorder=1,
    )
    ax.add_patch(shadow)

    card = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.08,rounding_size=0.18",
        facecolor="#FFFFFF", edgecolor=accent, linewidth=2.0, zorder=2,
    )
    ax.add_patch(card)

    band_h = 0.65
    band = FancyBboxPatch(
        (x, y + h - band_h), w, band_h,
        boxstyle="round,pad=0.08,rounding_size=0.15",
        facecolor=accent, edgecolor=accent, linewidth=1.0, zorder=3,
    )
    ax.add_patch(band)

    ax.text(
        x + w / 2, y + h - band_h / 2, badge,
        ha="center", va="center", fontsize=9.8, fontweight="bold", color="#FFFFFF", zorder=4,
    )
    ax.text(
        x + w / 2, y + h - 1.08, heading,
        ha="center", va="center", fontsize=11, fontweight="bold", color="#1E293B", zorder=4,
    )

    cy = y + h - 1.56
    for line in lines:
        ax.text(
            x + 0.2, cy, line,
            ha="left", va="top", fontsize=9.0, color="#334155", zorder=4,
        )
        cy -= 0.48

    ax.text(
        x + w / 2, y + 0.30, footer,
        ha="center", va="center", fontsize=8.4, fontweight="bold", color=accent,
        bbox=dict(boxstyle="round,pad=0.28", facecolor=tint, edgecolor="none"), zorder=4,
    )


def main() -> None:
    fig, ax = plt.subplots(figsize=(15.5, 5.8), dpi=300)
    fig.patch.set_facecolor("#F8FAFC")
    ax.set_facecolor("#F8FAFC")
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 6.2)
    ax.axis("off")

    ax.text(
        8.0, 5.65,
        "Cloud-Native Microservices, Kubernetes & Terraform IaC Architecture",
        ha="center", va="center", fontsize=16.5, fontweight="bold", color="#0F172A",
    )
    ax.text(
        8.0, 5.18,
        "AWS Infrastructure-as-Code -> Auto-Scaled Kubernetes Cluster -> Prometheus & Grafana Observability",
        ha="center", va="center", fontsize=10.2, color="#475569",
    )

    stages = [
        {
            "badge": "1. TERRAFORM IaC",
            "heading": "AWS Cloud Provisioning",
            "lines": [
                "• Custom VPC & Public Subnet",
                "• Internet Gateway & SG",
                "• EC2 Docker Host + S3",
            ],
            "footer": "terraform/*.tf",
            "accent": "#7C3AED",
            "tint": "#EDE9FE",
        },
        {
            "badge": "2. KUBERNETES",
            "heading": "Orchestration & Scaling",
            "lines": [
                "• Deployment (3 Replicas)",
                "• NodePort Service (80->8000)",
                "• HPA Auto-Scaling (70% CPU)",
            ],
            "footer": "k8s/*.yaml",
            "accent": "#2563EB",
            "tint": "#DBEAFE",
        },
        {
            "badge": "3. OBSERVABILITY",
            "heading": "Prometheus & Grafana",
            "lines": [
                "• FastAPI /metrics Exporter",
                "• 15s Prometheus Scraping",
                "• Latency & Uptime Dashboard",
            ],
            "footer": "monitoring/ + docker-compose",
            "accent": "#0D9488",
            "tint": "#CCFBF1",
        },
    ]

    xs = [0.7, 5.85, 11.0]
    w, h, y0 = 4.3, 3.65, 0.90
    for i, (x, st) in enumerate(zip(xs, stages)):
        draw_stage(ax, x, y0, w, h, **st)
        if i < len(stages) - 1:
            arr = FancyArrowPatch(
                (x + w + 0.14, y0 + h / 2),
                (xs[i + 1] - 0.14, y0 + h / 2),
                arrowstyle="-|>,head_length=8,head_width=5",
                color="#475569", linewidth=2.2, zorder=5,
            )
            ax.add_patch(arr)

    fig.tight_layout()
    fig.savefig(OUT_PATH, dpi=300, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"Saved diagram -> {OUT_PATH}")


if __name__ == "__main__":
    main()
