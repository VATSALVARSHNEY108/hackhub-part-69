#!/usr/bin/env python3
"""
Initialize hackathon data by running the scraper and populating the database
"""

from app import app
from hackathon_data_service import hackathon_service
import sys


def init_data():
    """Initialize the database with fresh hackathon data"""
    with app.app_context():
        print("Initializing hackathon data...")

        try:
            # Fetch and save hackathons
            result = hackathon_service.fetch_and_update_hackathons()

            if result['success']:
                print(f"✅ Successfully initialized hackathon data:")
                print(f"   - Fetched: {result['fetched']} hackathons")
                print(f"   - Saved: {result['saved']} new hackathons")
                print(f"   - Cleaned: {result['cleaned']} old hackathons")
                print(f"   - Timestamp: {result['timestamp']}")

                # Get stats
                stats = hackathon_service.get_hackathon_stats()
                print(f"\n📊 Database stats:")
                print(f"   - Total hackathons: {stats['total_hackathons']}")
                print(f"   - Active: {stats['active_hackathons']}")
                print(f"   - Upcoming: {stats['upcoming_hackathons']}")
                print(f"   - Platforms: {list(stats['platforms'].keys())}")

            else:
                print(f"❌ Error initializing data: {result.get('error', 'Unknown error')}")
                sys.exit(1)

        except Exception as e:
            print(f"❌ Fatal error: {e}")
            sys.exit(1)


if __name__ == "__main__":
    init_data()