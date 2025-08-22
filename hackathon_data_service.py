from hackathon_scraper import HackathonScraper
from models import db, Hackathon
from datetime import datetime, timedelta
import threading
import time
from typing import List, Dict


class HackathonDataService:
    """Service for managing live hackathon data updates"""

    def __init__(self):
        self.scraper = HackathonScraper()
        self.update_interval = 3600  # Update every hour
        self.is_running = False

    def fetch_and_update_hackathons(self) -> Dict:
        """Fetch new hackathons and update the database"""
        try:
            print("Starting hackathon data fetch...")

            # Get fresh hackathon data
            hackathons = self.scraper.get_all_hackathons()

            # Save to database
            saved_count = self.scraper.save_hackathons_to_db(hackathons)

            # Clean up old hackathons
            cleaned_count = self.cleanup_old_hackathons()

            result = {
                'success': True,
                'fetched': len(hackathons),
                'saved': saved_count,
                'cleaned': cleaned_count,
                'timestamp': datetime.utcnow().isoformat()
            }

            print(f"Hackathon update complete: {result}")
            return result

        except Exception as e:
            error_result = {
                'success': False,
                'error': str(e),
                'timestamp': datetime.utcnow().isoformat()
            }
            print(f"Error updating hackathons: {error_result}")
            return error_result

    def cleanup_old_hackathons(self) -> int:
        """Remove hackathons that ended more than 30 days ago"""
        try:
            cutoff_date = datetime.utcnow() - timedelta(days=30)

            old_hackathons = Hackathon.query.filter(
                Hackathon.end_date < cutoff_date
            ).all()

            count = len(old_hackathons)

            for hackathon in old_hackathons:
                db.session.delete(hackathon)

            db.session.commit()

            print(f"Cleaned up {count} old hackathons")
            return count

        except Exception as e:
            db.session.rollback()
            print(f"Error cleaning up old hackathons: {e}")
            return 0

    def get_active_hackathons(self, limit: int = 20) -> List[Dict]:
        """Get currently active hackathons"""
        try:
            hackathons = Hackathon.query.filter(
                Hackathon.status.in_(['active', 'upcoming'])
            ).order_by(Hackathon.start_date.asc()).limit(limit).all()

            return [h.to_dict() for h in hackathons]

        except Exception as e:
            print(f"Error fetching active hackathons: {e}")
            return []

    def get_hackathons_by_platform(self, platform: str) -> List[Dict]:
        """Get hackathons from a specific platform"""
        try:
            hackathons = Hackathon.query.filter(
                Hackathon.platform == platform,
                Hackathon.status.in_(['active', 'upcoming'])
            ).order_by(Hackathon.start_date.asc()).all()

            return [h.to_dict() for h in hackathons]

        except Exception as e:
            print(f"Error fetching {platform} hackathons: {e}")
            return []

    def get_hackathons_by_theme(self, theme: str) -> List[Dict]:
        """Get hackathons by theme/category"""
        try:
            # Use PostgreSQL-compatible JSON search for themes
            hackathons = Hackathon.query.filter(
                db.text("hackathon.themes::text ILIKE :theme_pattern"),
                Hackathon.status.in_(['active', 'upcoming'])
            ).params(theme_pattern=f'%{theme}%').order_by(Hackathon.start_date.asc()).all()

            return [h.to_dict() for h in hackathons]

        except Exception as e:
            print(f"Error fetching {theme} themed hackathons: {e}")
            return []

    def get_hackathon_by_id(self, hackathon_id: int) -> Dict:
        """Get a specific hackathon by ID"""
        try:
            hackathon = Hackathon.query.get(hackathon_id)
            if hackathon:
                return hackathon.to_dict()
            return {}

        except Exception as e:
            print(f"Error fetching hackathon {hackathon_id}: {e}")
            return {}

    def get_hackathon_stats(self) -> Dict:
        """Get statistics about hackathons in the database"""
        try:
            total = Hackathon.query.count()
            active = Hackathon.query.filter(Hackathon.status == 'active').count()
            upcoming = Hackathon.query.filter(Hackathon.status == 'upcoming').count()

            # Get platform distribution
            platforms = db.session.query(
                Hackathon.platform,
                db.func.count(Hackathon.id)
            ).group_by(Hackathon.platform).all()

            platform_stats = {platform: count for platform, count in platforms}

            return {
                'total_hackathons': total,
                'active_hackathons': active,
                'upcoming_hackathons': upcoming,
                'platforms': platform_stats,
                'last_updated': datetime.utcnow().isoformat()
            }

        except Exception as e:
            print(f"Error getting hackathon stats: {e}")
            return {
                'total_hackathons': 0,
                'active_hackathons': 0,
                'upcoming_hackathons': 0,
                'platforms': {},
                'error': str(e)
            }

    def start_background_updates(self):
        """Start background thread for periodic hackathon updates"""
        if self.is_running:
            print("Background updates already running")
            return

        self.is_running = True

        def update_loop():
            while self.is_running:
                try:
                    self.fetch_and_update_hackathons()
                    time.sleep(self.update_interval)
                except Exception as e:
                    print(f"Error in background update loop: {e}")
                    time.sleep(60)  # Wait 1 minute before retrying

        thread = threading.Thread(target=update_loop, daemon=True)
        thread.start()
        print("Started background hackathon updates")

    def stop_background_updates(self):
        """Stop background updates"""
        self.is_running = False
        print("Stopped background hackathon updates")


# Global service instance
hackathon_service = HackathonDataService()