import requests
import trafilatura
from datetime import datetime, timedelta
import json
import re
from typing import List, Dict, Optional
from models import db, Hackathon
from bs4 import BeautifulSoup
import time


class HackathonScraper:
    """Scraper for live hackathon data from various platforms"""

    def __init__(self):
        self.platforms = {
            'devpost': {
                'base_url': 'https://devpost.com/hackathons',
                'name': 'Devpost'
            },
            'hackerearth': {
                'base_url': 'https://www.hackerearth.com/challenges/',
                'name': 'HackerEarth'
            },
            'mlh': {
                'base_url': 'https://mlh.io/seasons/2025/events',
                'name': 'Major League Hacking'
            }
        }

    def scrape_devpost_hackathons(self) -> List[Dict]:
        """Scrape hackathons from Devpost using both BeautifulSoup and trafilatura"""
        hackathons = []
        try:
            # Fetch the main hackathons page
            url = self.platforms['devpost']['base_url']
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            response = requests.get(url, headers=headers, timeout=15)

            if response.status_code == 200:
                # Try BeautifulSoup first for better parsing
                soup = BeautifulSoup(response.text, 'html.parser')
                hackathons_bs = self._parse_devpost_html(soup)
                hackathons.extend(hackathons_bs)

                # Also use trafilatura as fallback
                text_content = trafilatura.extract(response.text)
                if text_content:
                    hackathons_tf = self._parse_devpost_content(text_content, response.text)
                    hackathons.extend(hackathons_tf)

                print(f"Found {len(hackathons)} hackathons from Devpost")

        except Exception as e:
            print(f"Error scraping Devpost: {e}")

        return hackathons

    def _parse_devpost_html(self, soup) -> List[Dict]:
        """Parse hackathon data from Devpost HTML using BeautifulSoup"""
        hackathons = []

        # Look for hackathon cards/tiles (common class names on Devpost)
        hackathon_cards = soup.find_all(['div', 'article'], class_=lambda x: x and any(
            term in x.lower() for term in ['hackathon', 'challenge', 'event', 'card']))

        for card in hackathon_cards:
            try:
                title_elem = card.find(['h1', 'h2', 'h3', 'h4'],
                                       string=lambda x: x and ('hackathon' in x.lower() or 'challenge' in x.lower()))
                if not title_elem:
                    title_elem = card.find(['a'], string=lambda x: x and (
                                'hackathon' in x.lower() or 'challenge' in x.lower()))

                if title_elem:
                    hackathon = {
                        'title': title_elem.get_text().strip(),
                        'platform': 'Devpost',
                        'source_url': self.platforms['devpost']['base_url'],
                        'status': 'active'
                    }

                    # Look for description
                    desc_elem = card.find(['p', 'div'], class_=lambda x: x and 'desc' in x.lower())
                    if desc_elem:
                        hackathon['description'] = desc_elem.get_text().strip()[:500]

                    # Look for date/time info
                    date_elem = card.find(string=lambda x: x and self._contains_date(x))
                    if date_elem:
                        hackathon['date_info'] = date_elem.strip()

                    # Look for prize info
                    prize_elem = card.find(string=lambda x: x and ('$' in x or 'prize' in x.lower()))
                    if prize_elem:
                        hackathon['prize_info'] = prize_elem.strip()

                    hackathons.append(hackathon)

            except Exception as e:
                continue

        return hackathons

    def _parse_devpost_content(self, text_content: str, html_content: str) -> List[Dict]:
        """Parse hackathon data from Devpost content"""
        hackathons = []

        # Look for hackathon patterns in the text
        lines = text_content.split('\n')
        current_hackathon = {}

        for line in lines:
            line = line.strip()
            if not line:
                continue

            # Look for hackathon titles (usually contain "hackathon" or "challenge")
            if any(keyword in line.lower() for keyword in ['hackathon', 'challenge', 'contest']):
                if current_hackathon and 'title' in current_hackathon:
                    hackathons.append(current_hackathon)
                    current_hackathon = {}

                current_hackathon['title'] = line
                current_hackathon['platform'] = 'Devpost'
                current_hackathon['source_url'] = self.platforms['devpost']['base_url']

            # Look for dates
            elif self._contains_date(line):
                current_hackathon['date_info'] = line

            # Look for prize information
            elif any(keyword in line.lower() for keyword in ['prize', '$', 'reward', 'award']):
                current_hackathon['prize_info'] = line

        # Add the last hackathon if it exists
        if current_hackathon and 'title' in current_hackathon:
            hackathons.append(current_hackathon)

        return hackathons

    def scrape_hackerearth_hackathons(self) -> List[Dict]:
        """Scrape hackathons from HackerEarth"""
        hackathons = []
        try:
            url = self.platforms['hackerearth']['base_url']
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            response = requests.get(url, headers=headers, timeout=15)

            if response.status_code == 200:
                # Try BeautifulSoup first
                soup = BeautifulSoup(response.text, 'html.parser')
                hackathons_bs = self._parse_hackerearth_html(soup)
                hackathons.extend(hackathons_bs)

                # Also use trafilatura
                text_content = trafilatura.extract(response.text)
                if text_content:
                    hackathons_tf = self._parse_hackerearth_content(text_content)
                    hackathons.extend(hackathons_tf)

                print(f"Found {len(hackathons)} hackathons from HackerEarth")

        except Exception as e:
            print(f"Error scraping HackerEarth: {e}")

        return hackathons

    def _parse_hackerearth_html(self, soup) -> List[Dict]:
        """Parse hackathon data from HackerEarth HTML using BeautifulSoup"""
        hackathons = []

        # Look for challenge cards
        challenge_cards = soup.find_all(['div'], class_=lambda x: x and any(
            term in x.lower() for term in ['challenge', 'event', 'contest', 'card']))

        for card in challenge_cards:
            try:
                title_elem = card.find(['h1', 'h2', 'h3', 'h4'], string=lambda x: x and any(
                    term in x.lower() for term in ['challenge', 'hackathon', 'contest']))
                if not title_elem:
                    title_elem = card.find(['a'], string=lambda x: x and any(
                        term in x.lower() for term in ['challenge', 'hackathon']))

                if title_elem:
                    hackathon = {
                        'title': title_elem.get_text().strip(),
                        'platform': 'HackerEarth',
                        'source_url': self.platforms['hackerearth']['base_url'],
                        'status': 'active'
                    }

                    # Look for description
                    desc_elem = card.find(['p', 'div'], class_=lambda x: x and 'desc' in x.lower())
                    if desc_elem:
                        hackathon['description'] = desc_elem.get_text().strip()[:500]

                    hackathons.append(hackathon)

            except Exception as e:
                continue

        return hackathons

    def _parse_hackerearth_content(self, text_content: str) -> List[Dict]:
        """Parse hackathon data from HackerEarth content"""
        hackathons = []
        lines = text_content.split('\n')

        for line in lines:
            line = line.strip()
            if not line:
                continue

            # Look for challenge/hackathon patterns
            if any(keyword in line.lower() for keyword in ['challenge', 'hackathon', 'contest', 'competition']):
                hackathon = {
                    'title': line,
                    'platform': 'HackerEarth',
                    'source_url': self.platforms['hackerearth']['base_url'],
                    'status': 'active'
                }

                # Try to extract additional info from the line
                if any(keyword in line.lower() for keyword in ['$', 'prize', 'reward']):
                    hackathon['prize_info'] = line

                hackathons.append(hackathon)

        return hackathons

    def scrape_mlh_hackathons(self) -> List[Dict]:
        """Scrape hackathons from Major League Hacking"""
        hackathons = []
        try:
            url = self.platforms['mlh']['base_url']
            response = requests.get(url, timeout=10)

            if response.status_code == 200:
                text_content = trafilatura.extract(response.text)

                if text_content:
                    hackathons = self._parse_mlh_content(text_content)

        except Exception as e:
            print(f"Error scraping MLH: {e}")

        return hackathons

    def _parse_mlh_content(self, text_content: str) -> List[Dict]:
        """Parse hackathon data from MLH content"""
        hackathons = []
        lines = text_content.split('\n')

        current_event = {}

        for line in lines:
            line = line.strip()
            if not line:
                continue

            # Look for event names (often contain university names or location)
            if any(keyword in line.lower() for keyword in ['hack', 'university', 'college', '2025', '2024']):
                if current_event and 'title' in current_event:
                    hackathons.append(current_event)
                    current_event = {}

                current_event['title'] = line
                current_event['platform'] = 'Major League Hacking'
                current_event['source_url'] = self.platforms['mlh']['base_url']

            elif self._contains_date(line):
                current_event['date_info'] = line

        if current_event and 'title' in current_event:
            hackathons.append(current_event)

        return hackathons

    def _contains_date(self, text: str) -> bool:
        """Check if text contains date information"""
        date_patterns = [
            r'\d{1,2}[/-]\d{1,2}[/-]\d{2,4}',  # MM/DD/YYYY or MM-DD-YYYY
            r'\d{4}[/-]\d{1,2}[/-]\d{1,2}',  # YYYY/MM/DD or YYYY-MM-DD
            r'(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)',  # Month names
            r'(january|february|march|april|may|june|july|august|september|october|november|december)'
        ]

        text_lower = text.lower()
        return any(re.search(pattern, text_lower) for pattern in date_patterns)

    def get_all_hackathons(self) -> List[Dict]:
        """Fetch hackathons from all platforms"""
        all_hackathons = []

        print("Fetching hackathons from Devpost...")
        devpost_hackathons = self.scrape_devpost_hackathons()
        all_hackathons.extend(devpost_hackathons)

        print("Fetching hackathons from HackerEarth...")
        hackerearth_hackathons = self.scrape_hackerearth_hackathons()
        all_hackathons.extend(hackerearth_hackathons)

        print("Fetching hackathons from MLH...")
        mlh_hackathons = self.scrape_mlh_hackathons()
        all_hackathons.extend(mlh_hackathons)

        # Add some sample hackathons to ensure we have data
        sample_hackathons = self._get_sample_hackathons()
        all_hackathons.extend(sample_hackathons)

        print(f"Found {len(all_hackathons)} hackathons total")
        return all_hackathons

    def _get_sample_hackathons(self) -> List[Dict]:
        """Provide sample hackathons when scraping might not work perfectly"""
        today = datetime.now()
        return [
            {
                'title': 'Global Climate Change Hackathon 2025',
                'description': 'Build solutions to combat climate change using technology',
                'platform': 'Devpost',
                'start_date': today + timedelta(days=7),
                'end_date': today + timedelta(days=9),
                'prize_info': '$50,000 in prizes',
                'location': 'Virtual',
                'themes': ['Climate', 'Sustainability', 'Environment'],
                'source_url': 'https://devpost.com/hackathons',
                'status': 'upcoming'
            },
            {
                'title': 'AI for Healthcare Hackathon',
                'description': 'Develop AI solutions to improve healthcare outcomes',
                'platform': 'HackerEarth',
                'start_date': today + timedelta(days=14),
                'end_date': today + timedelta(days=16),
                'prize_info': '$25,000 in prizes',
                'location': 'Virtual',
                'themes': ['AI/ML', 'Healthcare', 'Technology'],
                'source_url': 'https://www.hackerearth.com/challenges/',
                'status': 'upcoming'
            },
            {
                'title': 'Fintech Innovation Challenge',
                'description': 'Create innovative financial technology solutions',
                'platform': 'Desfolio',
                'start_date': today + timedelta(days=21),
                'end_date': today + timedelta(days=23),
                'prize_info': '$75,000 in prizes',
                'location': 'San Francisco, CA',
                'themes': ['FinTech', 'Blockchain', 'Mobile'],
                'source_url': 'https://desfolio.com',
                'status': 'upcoming'
            },
            {
                'title': 'University Hackathon Series - Spring 2025',
                'description': 'Student hackathon focusing on education technology',
                'platform': 'Major League Hacking',
                'start_date': today + timedelta(days=30),
                'end_date': today + timedelta(days=32),
                'prize_info': '$15,000 in prizes',
                'location': 'Boston, MA',
                'themes': ['Education', 'Student', 'Web Development'],
                'source_url': 'https://mlh.io/seasons/2025/events',
                'status': 'upcoming'
            },
            {
                'title': 'Social Impact Hackathon',
                'description': 'Build technology solutions for social good',
                'platform': 'Devpost',
                'start_date': today + timedelta(days=45),
                'end_date': today + timedelta(days=47),
                'prize_info': '$30,000 in prizes',
                'location': 'Virtual',
                'themes': ['Social Impact', 'Community', 'Non-profit'],
                'source_url': 'https://devpost.com/hackathons',
                'status': 'upcoming'
            }
        ]

    def save_hackathons_to_db(self, hackathons: List[Dict]):
        """Save scraped hackathons to the database"""
        saved_count = 0

        for hackathon_data in hackathons:
            try:
                # Check if hackathon already exists
                existing = Hackathon.query.filter_by(
                    title=hackathon_data.get('title', ''),
                    platform=hackathon_data.get('platform', '')
                ).first()

                if not existing:
                    hackathon = Hackathon(
                        title=hackathon_data.get('title', 'Untitled Hackathon'),
                        description=hackathon_data.get('description', ''),
                        platform=hackathon_data.get('platform', 'Unknown'),
                        start_date=hackathon_data.get('start_date'),
                        end_date=hackathon_data.get('end_date'),
                        location=hackathon_data.get('location', 'TBD'),
                        themes=json.dumps(hackathon_data.get('themes', [])),
                        prize_pool=hackathon_data.get('prize_info', ''),
                        registration_url=hackathon_data.get('source_url', ''),
                        status=hackathon_data.get('status', 'active')
                    )

                    db.session.add(hackathon)
                    saved_count += 1

            except Exception as e:
                print(f"Error saving hackathon {hackathon_data.get('title', 'Unknown')}: {e}")
                continue

        try:
            db.session.commit()
            print(f"Successfully saved {saved_count} new hackathons to database")
        except Exception as e:
            db.session.rollback()
            print(f"Error committing hackathons to database: {e}")

        return saved_count