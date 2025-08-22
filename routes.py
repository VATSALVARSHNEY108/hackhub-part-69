from flask import render_template, request, redirect, url_for, flash, jsonify
from app import app
from database import db
from models import Participant, Team, Hackathon
from team_matcher import TeamMatcher
from ai_assistant import get_ai_suggestion, get_project_ideas, get_team_formation_advice, \
    get_comprehensive_hackathon_help, get_hackathon_resources

# Import hackathon service if available, otherwise use fallback
try:
    from hackathon_data_service import hackathon_service

    HAS_HACKATHON_SERVICE = True
except ImportError:
    print("Hackathon data service not available - running in basic mode")
    hackathon_service = None
    HAS_HACKATHON_SERVICE = False
import json
from datetime import datetime


@app.route('/')
def index():
    participant_count = Participant.query.count()
    team_count = Team.query.count()
    hackathon_count = Hackathon.query.count()

    return render_template('index.html',
                           participant_count=participant_count,
                           team_count=team_count,
                           hackathon_count=hackathon_count)


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        try:
            # Parse skills and interests from comma-separated strings
            skills_str = request.form.get('skills', '')
            interests_str = request.form.get('interests', '')

            skills = [skill.strip() for skill in skills_str.split(',') if skill.strip()]
            interests = [interest.strip() for interest in interests_str.split(',') if interest.strip()]

            participant = Participant(
                name=request.form['name'],
                email=request.form['email'],
                role=request.form['role'],
                experience_level=request.form['experience_level'],
                skills=skills,
                interests=interests,
                preferred_team_size=int(request.form.get('preferred_team_size', 4)),
                availability=request.form['availability'],
                github_url=request.form.get('github_url', ''),
                linkedin_url=request.form.get('linkedin_url', '')
            )

            db.session.add(participant)
            db.session.commit()

            flash('Registration successful! You can now be matched with teams.', 'success')
            return redirect(url_for('participants'))

        except Exception as e:
            db.session.rollback()
            flash(f'Error during registration: {str(e)}', 'error')

    return render_template('register.html')


@app.route('/participants')
def participants():
    participants = Participant.query.all()
    return render_template('participants.html', participants=participants)


@app.route('/teams')
def teams():
    teams = Team.query.all()
    return render_template('teams.html', teams=teams)


@app.route('/hackathons')
def hackathons():
    hackathons = Hackathon.query.all()
    return render_template('hackathons.html', hackathons=hackathons)


@app.route('/generate-teams', methods=['POST'])
def generate_teams():
    try:
        # Get unassigned participants
        unassigned_participants = Participant.query.filter_by(team_id=None).all()

        if len(unassigned_participants) < 2:
            return jsonify({
                'success': False,
                'message': 'Need at least 2 unassigned participants to form teams'
            })

        # Initialize team matcher
        matcher = TeamMatcher()
        generated_teams = matcher.create_balanced_teams(unassigned_participants)

        teams_created = 0
        for team_data in generated_teams:
            # Create team
            team = Team(
                name=team_data['name'],
                description=team_data['description'],
                balance_score=team_data['balance_score'],
                tech_stack=team_data['suggested_tech_stack']
            )
            db.session.add(team)
            db.session.flush()  # Get team ID

            # Assign participants to team
            for participant_id in team_data['participant_ids']:
                participant = Participant.query.get(participant_id)
                if participant:
                    participant.team_id = team.id

            teams_created += 1

        db.session.commit()

        return jsonify({
            'success': True,
            'message': f'Successfully created {teams_created} teams!',
            'teams_created': teams_created
        })

    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'Error generating teams: {str(e)}'
        })


@app.route('/api/ai-chat', methods=['POST'])
def ai_chat():
    try:
        data = request.get_json()
        message = data.get('message', '')

        # Use Gemini-powered AI assistant for intelligent responses
        response = get_ai_suggestion(message)

        return jsonify({
            'success': True,
            'response': response
        })

    except Exception as e:
        print(f"AI Chat Error: {e}")
        return jsonify({
            'success': False,
            'response': f'Sorry, I encountered an error: {str(e)}'
        })


@app.route('/api/project-ideas', methods=['POST'])
def api_project_ideas():
    try:
        data = request.get_json()
        team_skills = data.get('team_skills', [])
        theme = data.get('theme', '')

        ideas = get_project_ideas(team_skills, theme)

        return jsonify({
            'success': True,
            'ideas': ideas
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error generating project ideas: {str(e)}'
        })


@app.route('/api/hackathon-resources')
def api_hackathon_resources():
    """Provide useful resources for hackathon participants"""
    try:
        resources = get_hackathon_resources()
        return jsonify({
            'success': True,
            'resources': resources
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error getting resources: {str(e)}'
        })


@app.route('/api/ai-help', methods=['POST'])
def ai_help():
    """Enhanced AI help endpoint for specific hackathon questions"""
    try:
        data = request.get_json()
        query = data.get('query', '')

        # Use the comprehensive help function
        response = get_comprehensive_hackathon_help(query)

        return jsonify({
            'success': True,
            'response': response,
            'query': query
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'response': f'Sorry, I encountered an error: {str(e)}'
        })


@app.route('/api/team-stats')
def team_stats():
    try:
        teams = Team.query.all()
        participants = Participant.query.all()

        # Role distribution
        role_counts = {}
        for participant in participants:
            role = participant.role
            role_counts[role] = role_counts.get(role, 0) + 1

        # Experience distribution
        experience_counts = {}
        for participant in participants:
            exp = participant.experience_level
            experience_counts[exp] = experience_counts.get(exp, 0) + 1

        # Team size distribution
        team_sizes = {}
        for team in teams:
            size = len(team.participants)
            team_sizes[str(size)] = team_sizes.get(str(size), 0) + 1

        return jsonify({
            'role_distribution': role_counts,
            'experience_distribution': experience_counts,
            'team_size_distribution': team_sizes,
            'total_participants': len(participants),
            'total_teams': len(teams),
            'unassigned_participants': len([p for p in participants if p.team_id is None])
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error fetching stats: {str(e)}'
        })


# Live Hackathon Data Routes
@app.route('/live-hackathons')
def live_hackathons():
    """Display live hackathons from various platforms"""
    return render_template('live_hackathons.html')


@app.route('/api/live-hackathons')
def api_live_hackathons():
    """Get live hackathon data"""
    try:
        platform = request.args.get('platform', '')
        theme = request.args.get('theme', '')
        limit = int(request.args.get('limit', 20))

        if not HAS_HACKATHON_SERVICE:
            # Fallback to database query when hackathon service is not available
            hackathons_query = Hackathon.query.filter(Hackathon.status.in_(['active', 'upcoming']))
            if platform:
                hackathons_query = hackathons_query.filter(Hackathon.platform == platform)
            hackathons = [h.to_dict() for h in hackathons_query.limit(limit).all()]
        else:
            if platform:
                hackathons = hackathon_service.get_hackathons_by_platform(platform)
            elif theme:
                hackathons = hackathon_service.get_hackathons_by_theme(theme)
            else:
                hackathons = hackathon_service.get_active_hackathons(limit)

        return jsonify({
            'success': True,
            'hackathons': hackathons,
            'count': len(hackathons)
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error fetching hackathons: {str(e)}'
        })


@app.route('/api/hackathon-stats')
def api_hackathon_stats():
    """Get hackathon statistics"""
    try:
        if HAS_HACKATHON_SERVICE:
            stats = hackathon_service.get_hackathon_stats()
        else:
            # Fallback stats calculation
            total = Hackathon.query.count()
            active = Hackathon.query.filter(Hackathon.status == 'active').count()
            upcoming = Hackathon.query.filter(Hackathon.status == 'upcoming').count()
            stats = {
                'total_hackathons': total,
                'active_hackathons': active,
                'upcoming_hackathons': upcoming,
                'platforms': {}
            }
        return jsonify({
            'success': True,
            'stats': stats
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error fetching hackathon stats: {str(e)}'
        })


@app.route('/api/update-hackathons', methods=['POST'])
def api_update_hackathons():
    """Manually trigger hackathon data update"""
    try:
        if not HAS_HACKATHON_SERVICE:
            # Fallback: Run the init script to populate with sample data
            print("Hackathon service not available, using fallback data initialization...")
            try:
                # Import and run the initialization directly
                from init_hackathon_data import init_data
                init_data()

                # Get updated stats
                total = Hackathon.query.count()
                active = Hackathon.query.filter(Hackathon.status == 'active').count()
                upcoming = Hackathon.query.filter(Hackathon.status == 'upcoming').count()

                result = {
                    'success': True,
                    'fetched': 0,
                    'saved': total,
                    'cleaned': 0,
                    'message': f'Fallback data initialization completed. Total hackathons: {total}'
                }
            except Exception as fallback_error:
                result = {'success': False, 'error': f'Fallback initialization failed: {str(fallback_error)}'}
        else:
            print("Manual hackathon update triggered...")
            result = hackathon_service.fetch_and_update_hackathons()
            print(f"Update result: {result}")
        return jsonify(result)

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })


@app.route('/admin/refresh-hackathons')
def admin_refresh_hackathons():
    """Admin page to manually refresh hackathon data"""
    try:
        if HAS_HACKATHON_SERVICE:
            result = hackathon_service.fetch_and_update_hackathons()
            if result['success']:
                flash(f'Successfully updated hackathons! Fetched: {result["fetched"]}, Saved: {result["saved"]}',
                      'success')
            else:
                flash(f'Error updating hackathons: {result.get("error", "Unknown error")}', 'error')
        else:
            flash('Hackathon scraping service not available', 'error')

    except Exception as e:
        flash(f'Error: {str(e)}', 'error')

    return redirect(url_for('live_hackathons'))


@app.route('/hackathon/<int:hackathon_id>')
def hackathon_detail(hackathon_id):
    """Display detailed view of a specific hackathon"""
    if HAS_HACKATHON_SERVICE:
        hackathon = hackathon_service.get_hackathon_by_id(hackathon_id)
    else:
        h = Hackathon.query.get(hackathon_id)
        hackathon = h.to_dict() if h else {}
    if not hackathon:
        flash('Hackathon not found', 'error')
        return redirect(url_for('live_hackathons'))

    return render_template('hackathon_detail.html', hackathon=hackathon)


@app.route('/api/hackathon/<int:hackathon_id>')
def api_hackathon_detail(hackathon_id):
    """Get detailed hackathon data via API"""
    try:
        if HAS_HACKATHON_SERVICE:
            hackathon = hackathon_service.get_hackathon_by_id(hackathon_id)
        else:
            h = Hackathon.query.get(hackathon_id)
            hackathon = h.to_dict() if h else {}
        if hackathon:
            return jsonify({
                'success': True,
                'hackathon': hackathon
            })
        else:
            return jsonify({
                'success': False,
                'message': 'Hackathon not found'
            }), 404

    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error fetching hackathon: {str(e)}'
        }), 500


# Error handlers
@app.errorhandler(404)
def not_found_error(error):
    return render_template('404.html'), 404


@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('500.html'), 500
