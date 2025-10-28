from app import db
from app.models import LocationHistory
from datetime import datetime

def log_location_changes(old_location, new_location, action, changed_by='system'):
    """Log changes to location in history table"""
    changes = {}
    
    # Compare all fields
    for field in ['code', 'status', 'operational_status', 'name', 'other_name', 
                  'description', 'mode', 'type', 'telecom', 'part_of', 'department',
                  'contact_person', 'contact_person_telecom', 'how_to_find', 'use_for']:
        old_value = getattr(old_location, field, None)
        new_value = getattr(new_location, field, None)
        
        if old_value != new_value:
            changes[field] = {
                'old': old_value,
                'new': new_value
            }
    
    # Create history record
    history = LocationHistory(
        location_id=old_location.id,
        action=action,
        changes=changes if changes else None,
        changed_by=changed_by,
        snapshot=old_location.to_dict()  # Store complete snapshot
    )
    
    db.session.add(history)
    return history

def create_location_history(location_id, action, changes, changed_by='system', snapshot=None):
    """Create a new history record for a location"""
    history = LocationHistory(
        location_id=location_id,
        action=action,
        changes=changes,
        changed_by=changed_by,
        snapshot=snapshot
    )
    db.session.add(history)
    return history