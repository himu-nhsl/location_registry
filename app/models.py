from app import db
from datetime import datetime
from sqlalchemy import JSON
import random
import string

class Location(db.Model):
    __tablename__ = 'locations'
    
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(50), unique=True, nullable=False, index=True)
    status = db.Column(db.String(20), nullable=False, default='active')
    operational_status = db.Column(db.String(20), nullable=False, default='operational')
    name = db.Column(db.String(200), nullable=False, index=True)
    other_name = db.Column(db.String(200))
    description = db.Column(db.Text)
    mode = db.Column(db.String(20), nullable=False, default='instance')
    type = db.Column(db.String(50), nullable=False)
    telecom = db.Column(db.String(200))
    part_of = db.Column(db.Integer, db.ForeignKey('locations.id'))
    department = db.Column(db.String(100))
    contact_person = db.Column(db.String(100))
    contact_person_telecom = db.Column(db.String(100))
    how_to_find = db.Column(db.Text)
    use_for = db.Column(db.Text)
    is_deleted = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_updated = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    updated_by = db.Column(db.String(100), default='system')
    
    # Relationships
    children = db.relationship('Location', backref=db.backref('parent', remote_side=[id]))
    history = db.relationship('LocationHistory', backref='location', lazy=True)
    
    @staticmethod
    def generate_random_code(length=6):
        """Generate a random code using consonants only"""
        # Define consonants (excluding vowels)
        consonants = 'BCDFGHJKLMNPQRSTVWXYZ'
        return ''.join(random.choice(consonants) for _ in range(length))
    
    @staticmethod
    def is_code_unique(code):
        """Check if a code is unique in the database"""
        return Location.query.filter_by(code=code).first() is None
    
    @staticmethod
    def generate_unique_code(length=6, max_attempts=10):
        """Generate a unique random code"""
        for _ in range(max_attempts):
            code = Location.generate_random_code(length)
            if Location.is_code_unique(code):
                return code
        # If all attempts fail, add numbers to make it unique
        base_code = Location.generate_random_code(length-2)
        return base_code + str(random.randint(10, 99))
    
    def to_dict(self):
        return {
            'id': self.id,
            'code': self.code,
            'status': self.status,
            'operational_status': self.operational_status,
            'name': self.name,
            'other_name': self.other_name,
            'description': self.description,
            'mode': self.mode,
            'type': self.type,
            'telecom': self.telecom,
            'part_of': self.part_of,
            'department': self.department,
            'contact_person': self.contact_person,
            'contact_person_telecom': self.contact_person_telecom,
            'how_to_find': self.how_to_find,
            'use_for': self.use_for,
            'is_deleted': self.is_deleted,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'last_updated': self.last_updated.isoformat() if self.last_updated else None,
            'updated_by': self.updated_by,
            'parent_name': self.parent.name if self.parent else None
        }

class LocationHistory(db.Model):
    __tablename__ = 'location_history'
    
    id = db.Column(db.Integer, primary_key=True)
    location_id = db.Column(db.Integer, db.ForeignKey('locations.id'), nullable=False)
    action = db.Column(db.String(50), nullable=False)
    changes = db.Column(JSON)
    changed_by = db.Column(db.String(100), default='system')
    changed_at = db.Column(db.DateTime, default=datetime.utcnow)
    snapshot = db.Column(JSON)
    
    def to_dict(self):
        return {
            'id': self.id,
            'location_id': self.location_id,
            'action': self.action,
            'changes': self.changes,
            'changed_by': self.changed_by,
            'changed_at': self.changed_at.isoformat() if self.changed_at else None
        }