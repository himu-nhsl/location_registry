from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from app import db
from app.models import Location, LocationHistory
from app.forms import LocationForm, LocationSearchForm
from app.utils import log_location_changes, create_location_history
from functools import wraps
from datetime import datetime

main_bp = Blueprint('main', __name__)

# Simple admin check decorator (we'll enhance this later with proper auth)
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # For now, we'll use a simple check. Later we'll implement proper authentication
        # You can change this to check for a secret key, session, or environment variable
        admin_key = request.args.get('admin', '')
        if admin_key != 'secret123':  # Change this to a secure key
            flash('Admin access required.', 'danger')
            return redirect(url_for('main.public_locations'))
        return f(*args, **kwargs)
    return decorated_function

# Make public locations the default landing page
@main_bp.route('/')
def index():
    """Default landing page - redirect to public locations"""
    return redirect(url_for('main.public_locations'))

@main_bp.route('/admin')
@admin_required
def admin_dashboard():
    """Admin dashboard - requires admin access"""
    total_locations = Location.query.filter_by(is_deleted=False).count()
    active_locations = Location.query.filter_by(is_deleted=False, status='active').count()
    operational_locations = Location.query.filter_by(is_deleted=False, operational_status='operational').count()
    
    recent_locations = Location.query.filter_by(is_deleted=False)\
        .order_by(Location.last_updated.desc())\
        .limit(10)\
        .all()
    
    return render_template('index.html',
                         total_locations=total_locations,
                         active_locations=active_locations,
                         operational_locations=operational_locations,
                         recent_locations=recent_locations)

@main_bp.route('/admin/locations')
@admin_required
def locations_list():
    """List all locations with search and filter - admin only"""
    page = request.args.get('page', 1, type=int)
    search_form = LocationSearchForm(request.args)
    
    query = Location.query.filter_by(is_deleted=False)
    
    # Apply filters
    if search_form.search.data:
        search_term = f"%{search_form.search.data}%"
        query = query.filter(
            (Location.name.ilike(search_term)) |
            (Location.code.ilike(search_term)) |
            (Location.other_name.ilike(search_term)) |
            (Location.description.ilike(search_term))
        )
    
    if search_form.status.data:
        query = query.filter(Location.status == search_form.status.data)
    
    if search_form.type.data:
        query = query.filter(Location.type == search_form.type.data)
    
    locations = query.order_by(Location.name).paginate(
        page=page, per_page=10, error_out=False
    )
    
    return render_template('locations/list.html',
                         locations=locations,
                         form=search_form)

@main_bp.route('/admin/locations/create', methods=['GET', 'POST'])
@admin_required
def location_create():
    """Create new location - admin only"""
    form = LocationForm()
    
    # Generate a unique code for new locations (only on GET request)
    if request.method == 'GET':
        suggested_code = Location.generate_unique_code()
        form.code.data = suggested_code
        
        form.part_of.choices = [('', 'Select Parent Location')]
        try:
            locations = Location.query.filter_by(is_deleted=False).order_by(Location.name).all()
            form.part_of.choices += [
                (str(loc.id), f"{loc.code} - {loc.name}") 
                for loc in locations
            ]
        except Exception as e:
            print(f"Error loading parent locations: {e}")
    
    if form.validate_on_submit():
        try:
            # Check if code already exists
            existing = Location.query.filter_by(code=form.code.data).first()
            if existing:
                flash('Location code already exists. Please use a different code.', 'danger')
                return render_template('locations/create.html', form=form)
            
            # Handle empty part_of value
            part_of_value = None
            if form.part_of.data and form.part_of.data.strip():
                try:
                    part_of_value = int(form.part_of.data)
                except ValueError:
                    part_of_value = None
            
            location = Location(
                code=form.code.data,
                status=form.status.data,
                operational_status=form.operational_status.data,
                name=form.name.data,
                other_name=form.other_name.data,
                description=form.description.data,
                mode=form.mode.data,
                type=form.type.data,
                telecom=form.telecom.data,
                part_of=part_of_value,
                department=form.department.data if form.department.data else None,
                contact_person=form.contact_person.data,
                contact_person_telecom=form.contact_person_telecom.data,
                how_to_find=form.how_to_find.data,
                use_for=form.use_for.data,
                updated_by=1
            )
            
            db.session.add(location)
            db.session.commit()
            
            # Create history record
            create_location_history(
                location_id=location.id,
                action='created',
                changes={'action': 'Location created'},
                changed_by=1,
                snapshot=location.to_dict()
            )
            db.session.commit()
            
            flash(f'Location "{location.name}" has been created successfully!', 'success')
            
            # Preserve admin parameter in redirect
            if request.args.get('admin') or request.form.get('admin'):
                return redirect(url_for('main.location_detail', location_id=location.id, admin='secret123'))
            else:
                return redirect(url_for('main.location_detail', location_id=location.id))
            
        except Exception as e:
            db.session.rollback()
            flash(f'Error creating location: {str(e)}', 'danger')
            return render_template('locations/create.html', form=form)
    
    return render_template('locations/create.html', form=form)


@main_bp.route('/admin/locations/<int:location_id>/edit', methods=['GET', 'POST'])
@admin_required
def location_edit(location_id):
    """Edit existing location - admin only"""
    location = Location.query.get_or_404(location_id)
    form = LocationForm(obj=location)
    
    if request.method == 'GET':
        form.part_of.choices = [('', 'Select Parent Location')]
        try:
            locations = Location.query.filter_by(is_deleted=False).order_by(Location.name).all()
            form.part_of.choices += [
                (str(loc.id), f"{loc.code} - {loc.name}") 
                for loc in locations
            ]
        except Exception as e:
            print(f"Error loading parent locations: {e}")
    
    if form.validate_on_submit():
        try:
            # Store old state for history
            old_location_data = location.to_dict()
            
            # Handle empty part_of value
            part_of_value = None
            if form.part_of.data and form.part_of.data.strip():
                try:
                    part_of_value = int(form.part_of.data)
                except ValueError:
                    part_of_value = None
            
            # Update location
            location.code = form.code.data
            location.status = form.status.data
            location.operational_status = form.operational_status.data
            location.name = form.name.data
            location.other_name = form.other_name.data
            location.description = form.description.data
            location.mode = form.mode.data
            location.type = form.type.data
            location.telecom = form.telecom.data
            location.part_of = part_of_value
            location.department = form.department.data if form.department.data else None
            location.contact_person = form.contact_person.data
            location.contact_person_telecom = form.contact_person_telecom.data
            location.how_to_find = form.how_to_find.data
            location.use_for = form.use_for.data
            
            # Log changes
            log_location_changes(
                Location.query.get(location_id),
                location,
                'updated'
            )
            db.session.commit()
            
            flash(f'Location "{location.name}" has been updated successfully!', 'success')
            
            # Preserve admin parameter in redirect
            if request.args.get('admin') or request.form.get('admin'):
                return redirect(url_for('main.location_detail', location_id=location.id, admin='secret123'))
            else:
                return redirect(url_for('main.location_detail', location_id=location.id))
            
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating location: {str(e)}', 'danger')
            return render_template('locations/edit.html', form=form, location=location)
    
    return render_template('locations/edit.html', form=form, location=location)

@main_bp.route('/admin/locations/<int:location_id>')
@admin_required
def location_detail(location_id):
    """Show location details and history - admin only"""
    location = Location.query.get_or_404(location_id)
    history = LocationHistory.query.filter_by(location_id=location_id)\
        .order_by(LocationHistory.changed_at.desc())\
        .all()
    
    return render_template('locations/detail.html',
                         location=location,
                         history=history)


@main_bp.route('/admin/locations/<int:location_id>/delete', methods=['POST'])
@admin_required
def location_delete(location_id):
    """Soft delete location - admin only"""
    location = Location.query.get_or_404(location_id)
    
    # Store snapshot before deletion
    snapshot = location.to_dict()
    
    # Soft delete
    location.is_deleted = True
    
    # Create history record
    create_location_history(
        location_id=location.id,
        action='deleted',
        changes={'action': 'Location soft deleted'},
        changed_by=1,
        snapshot=snapshot
    )
    db.session.commit()
    
    flash(f'Location "{location.name}" has been deleted successfully!', 'success')
    
    # Preserve admin parameter - check both GET params and form data
    if request.args.get('admin') or request.form.get('admin'):
        return redirect(url_for('main.locations_list', admin='secret123'))
    else:
        return redirect(url_for('main.locations_list'))    

# Public routes (no admin required)
@main_bp.route('/public/locations')
def public_locations():
    """Public view of all locations with search functionality and pagination"""
    page = request.args.get('page', 1, type=int)
    search_term = request.args.get('search', '')
    
    # Build query for non-deleted locations
    query = Location.query.filter_by(is_deleted=False)
    
    # Apply search filter if provided
    if search_term:
        query = query.filter(
            (Location.name.ilike(f'%{search_term}%')) |
            (Location.code.ilike(f'%{search_term}%')) |
            (Location.other_name.ilike(f'%{search_term}%')) |
            (Location.description.ilike(f'%{search_term}%')) |
            (Location.type.ilike(f'%{search_term}%'))
        )
    
    # Order by name and paginate (20 per page)
    locations = query.order_by(Location.name).paginate(
        page=page, per_page=20, error_out=False
    )
    
    # Calculate stats for the template
    total_locations = Location.query.filter_by(is_deleted=False).count()
    active_locations = Location.query.filter_by(is_deleted=False, status='active').count()
    operational_locations = Location.query.filter_by(is_deleted=False, operational_status='operational').count()
    hospital_count = Location.query.filter_by(is_deleted=False, type='hospital').count()
    
    return render_template('public/locations.html', 
                         locations=locations, 
                         search_term=search_term,
                         now=datetime.now(),
                         total_locations=total_locations,
                         active_locations=active_locations,
                         operational_locations=operational_locations,
                         hospital_count=hospital_count)

@main_bp.route('/public/locations/<int:location_id>')
def public_location_detail(location_id):
    """Public view of location details"""
    location = Location.query.filter_by(id=location_id, is_deleted=False).first_or_404()
    
    return render_template('public/location_detail.html', location=location)

# API routes (public)
@main_bp.route('/api/locations')
def api_locations():
    """JSON API for locations"""
    locations = Location.query.filter_by(is_deleted=False).all()
    return jsonify({
        'status': 'success',
        'count': len(locations),
        'data': [location.to_dict() for location in locations]
    })

@main_bp.route('/api/locations/simple')
def api_locations_simple():
    """JSON API for simplified locations list"""
    try:
        locations = Location.query.filter_by(is_deleted=False).order_by(Location.name).all()
        
        simplified_locations = []
        for location in locations:
            simplified_locations.append({
                'code': location.code,
                'name': location.name,
                'type': location.type,
                'status': location.status
            })
        
        return jsonify({
            'status': 'success',
            'count': len(simplified_locations),
            'data': simplified_locations
        })
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

@main_bp.route('/api/locations/<int:location_id>')
def api_location_detail(location_id):
    """JSON API for single location"""
    location = Location.query.get_or_404(location_id)
    return jsonify({
        'status': 'success',
        'data': location.to_dict()
    })

@main_bp.route('/api/locations/<int:location_id>/history')
def api_location_history(location_id):
    """JSON API for location history"""
    history = LocationHistory.query.filter_by(location_id=location_id)\
        .order_by(LocationHistory.changed_at.desc())\
        .all()
    return jsonify({
        'status': 'success',
        'count': len(history),
        'data': [h.to_dict() for h in history]
    })

@main_bp.route('/api/generate-code')
@admin_required
def generate_random_code():
    """API endpoint to generate a random unique code"""
    try:
        code = Location.generate_unique_code()
        return jsonify({
            'success': True,
            'code': code
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500