// Live Hackathons JavaScript functionality
class LiveHackathons {
    constructor() {
        this.hackathons = [];
        this.currentFilters = {
            platform: "",
            theme: "",
        };

        this.init();
    }

    init() {
        this.bindEvents();
        this.loadHackathonStats();
        this.loadHackathons();
    }

    bindEvents() {
        // Refresh button
        document.getElementById("refreshBtn").addEventListener("click", () => {
            this.refreshData();
        });

        // Platform filters
        document.querySelectorAll('input[name="platform"]').forEach((radio) => {
            radio.addEventListener("change", (e) => {
                this.currentFilters.platform = e.target.value;
                this.loadHackathons();
            });
        });

        // Theme filters
        document.querySelectorAll(".theme-filter").forEach((button) => {
            button.addEventListener("click", (e) => {
                e.preventDefault();
                console.log("Theme button clicked:", e.target.dataset.theme);

                // Remove active class from all theme buttons
                document.querySelectorAll(".theme-filter").forEach((btn) => {
                    btn.classList.remove("active");
                });

                // Add active class to clicked button
                e.target.classList.add("active");

                this.currentFilters.theme = e.target.dataset.theme;
                console.log("Current filters:", this.currentFilters);
                this.loadHackathons();
            });
        });

        // Clear filters
        document
            .getElementById("clearFilters")
            .addEventListener("click", () => {
                this.clearFilters();
            });
    }

    async loadHackathonStats() {
        try {
            const response = await fetch("/api/hackathon-stats");
            const data = await response.json();

            if (data.success) {
                const stats = data.stats;
                document.getElementById("totalHackathons").textContent =
                    stats.total_hackathons || 0;
                document.getElementById("activeHackathons").textContent =
                    stats.active_hackathons || 0;
                document.getElementById("upcomingHackathons").textContent =
                    stats.upcoming_hackathons || 0;
                document.getElementById("platformCount").textContent =
                    Object.keys(stats.platforms || {}).length;
            }
        } catch (error) {
            console.error("Error loading hackathon stats:", error);
        }
    }

    async loadHackathons() {
        this.showLoading();

        try {
            const params = new URLSearchParams();
            if (this.currentFilters.platform) {
                params.append("platform", this.currentFilters.platform);
            }
            if (this.currentFilters.theme) {
                params.append("theme", this.currentFilters.theme);
            }

            const response = await fetch(`/api/live-hackathons?${params}`);
            const data = await response.json();

            if (data.success) {
                this.hackathons = data.hackathons;
                this.renderHackathons();
            } else {
                this.showError(data.message);
            }
        } catch (error) {
            console.error("Error loading hackathons:", error);
            this.showError("Failed to load hackathons. Please try again.");
        }
    }

    renderHackathons() {
        const grid = document.getElementById("hackathonsGrid");
        const template = document.getElementById(
            "hackathon-card-template",
        ).innerHTML;

        if (this.hackathons.length === 0) {
            this.showNoResults();
            return;
        }

        let html = "";

        this.hackathons.forEach((hackathon) => {
            const card = this.createHackathonCard(hackathon, template);
            html += card;
        });

        grid.innerHTML = html;
        this.showGrid();
    }

    createHackathonCard(hackathon, template) {
        const statusClass = this.getStatusClass(hackathon.status);
        const dateRange = this.formatDateRange(
            hackathon.start_date,
            hackathon.end_date,
        );
        const themeBadges = this.createThemeBadges(hackathon.themes);

        return template
            .replace(/{platform}/g, hackathon.platform || "Unknown")
            .replace(/{statusClass}/g, statusClass)
            .replace(/{status}/g, (hackathon.status || "active").toUpperCase())
            .replace(/{title}/g, hackathon.title || "Untitled Hackathon")
            .replace(
                /{description}/g,
                this.truncateText(
                    hackathon.description || "No description available",
                    120,
                ),
            )
            .replace(/{location}/g, hackathon.location || "Location TBD")
            .replace(/{dateDisplay}/g, dateRange ? "block" : "none")
            .replace(/{dateRange}/g, dateRange || "")
            .replace(/{prizeDisplay}/g, hackathon.prize_pool ? "block" : "none")
            .replace(/{prizePool}/g, hackathon.prize_pool || "")
            .replace(/{themesDisplay}/g, themeBadges ? "block" : "none")
            .replace(/{themeBadges}/g, themeBadges)
            .replace(/{registrationUrl}/g, hackathon.registration_url || "#")
            .replace(/{id}/g, hackathon.id);
    }

    getStatusClass(status) {
        switch (status) {
            case "active":
                return "bg-success";
            case "upcoming":
                return "bg-warning";
            case "ended":
                return "bg-secondary";
            default:
                return "bg-primary";
        }
    }

    formatDateRange(startDate, endDate) {
        if (!startDate || !endDate) return "";

        try {
            const start = new Date(startDate);
            const end = new Date(endDate);

            const startStr = start.toLocaleDateString("en-US", {
                month: "short",
                day: "numeric",
            });
            const endStr = end.toLocaleDateString("en-US", {
                month: "short",
                day: "numeric",
            });

            if (
                start.getFullYear() === end.getFullYear() &&
                start.getMonth() === end.getMonth()
            ) {
                return `${startStr} - ${end.getDate()}`;
            }

            return `${startStr} - ${endStr}`;
        } catch (error) {
            return "";
        }
    }

    createThemeBadges(themes) {
        if (!themes || !Array.isArray(themes) || themes.length === 0) {
            return "";
        }

        return themes
            .map(
                (theme) =>
                    `<span class="badge bg-light text-dark">${theme}</span>`,
            )
            .join(" ");
    }

    truncateText(text, maxLength) {
        if (text.length <= maxLength) return text;
        return text.substring(0, maxLength).trim() + "...";
    }

    showLoading() {
        document.getElementById("loadingState").style.display = "block";
        document.getElementById("hackathonsGrid").style.display = "none";
        document.getElementById("noResults").style.display = "none";
    }

    showGrid() {
        document.getElementById("loadingState").style.display = "none";
        document.getElementById("hackathonsGrid").style.display = "flex";
        document.getElementById("noResults").style.display = "none";
    }

    showNoResults() {
        document.getElementById("loadingState").style.display = "none";
        document.getElementById("hackathonsGrid").style.display = "none";
        document.getElementById("noResults").style.display = "block";
    }

    showError(message) {
        document.getElementById("loadingState").style.display = "none";
        document.getElementById("hackathonsGrid").style.display = "none";
        document.getElementById("noResults").style.display = "block";

        // Update no results message for error
        const noResultsDiv = document.getElementById("noResults");
        noResultsDiv.querySelector("h4").textContent =
            "Error Loading Hackathons";
        noResultsDiv.querySelector("p").textContent = message;
    }

    clearFilters() {
        // Reset platform filter
        document.getElementById("platform-all").checked = true;

        // Reset theme filter
        document.querySelectorAll(".theme-filter").forEach((btn) => {
            btn.classList.remove("active");
        });
        document
            .querySelector('.theme-filter[data-theme=""]')
            .classList.add("active");

        // Reset filters and reload
        this.currentFilters = { platform: "", theme: "" };
        this.loadHackathons();
    }

    async refreshData() {
        const refreshBtn = document.getElementById("refreshBtn");
        const originalText = refreshBtn.innerHTML;

        // Show loading state
        refreshBtn.innerHTML =
            '<i class="fas fa-spinner fa-spin"></i> Updating...';
        refreshBtn.disabled = true;

        try {
            // Trigger data update
            const response = await fetch("/api/update-hackathons", {
                method: "POST",
            });

            const result = await response.json();

            if (result.success) {
                // Reload stats and hackathons
                await this.loadHackathonStats();
                await this.loadHackathons();

                // Show success message
                this.showToast("Data updated successfully!", "success");
            } else {
                this.showToast("Error updating data: " + result.error, "error");
            }
        } catch (error) {
            console.error("Error refreshing data:", error);
            this.showToast("Failed to refresh data", "error");
        } finally {
            // Restore button
            refreshBtn.innerHTML = originalText;
            refreshBtn.disabled = false;
        }
    }

    showToast(message, type = "info") {
        // Simple toast notification (you could replace with a proper toast library)
        const toast = document.createElement("div");
        toast.className = `alert alert-${type === "error" ? "danger" : "success"} position-fixed`;
        toast.style.cssText =
            "top: 20px; right: 20px; z-index: 9999; min-width: 300px;";
        toast.textContent = message;

        document.body.appendChild(toast);

        setTimeout(() => {
            toast.remove();
        }, 3000);
    }
}

// Initialize when DOM is ready
document.addEventListener("DOMContentLoaded", () => {
    new LiveHackathons();
});
