from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, BooleanField, SubmitField, IntegerField
from wtforms.validators import DataRequired, Length, Optional, NumberRange
from app.models import Location

class LocationForm(FlaskForm):
    # Core identifiers
    code = StringField('Location Code', validators=[DataRequired(), Length(1, 50)])
    
    # Status fields
    status = SelectField('Status', choices=[
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('suspended', 'Suspended')
    ], validators=[DataRequired()])
    
    operational_status = SelectField('Operational Status', choices=[
        ('operational', 'Operational'),
        ('closed', 'Closed'),
        ('temporary-closed', 'Temporarily Closed'),
        ('under-construction', 'Under Construction')
    ], validators=[DataRequired()])
    
    mode = SelectField('Mode', choices=[
        ('instance', 'Instance'),
        ('kind', 'Kind')
    ], validators=[DataRequired()])
    
    # Basic information
    name = StringField('Location Name', validators=[DataRequired(), Length(1, 200)])
    other_name = StringField('Other Name', validators=[Optional(), Length(1, 200)])
    description = TextAreaField('Description', validators=[Optional()])
    
    type = SelectField('Type', choices=[
        ('hospital', 'Hospital'),
        ('clinic', 'Clinic'),
        ('pharmacy', 'Pharmacy'),
        ('laboratory', 'Laboratory'),
        ('imaging-center', 'Imaging Center'),
        ('emergency-room', 'Emergency Room'),
        ('inpatient-ward', 'Inpatient Ward'),
        ('outpatient-department', 'Outpatient Department'),
        ('surgical-unit', 'Surgical Unit'),
        ('maternity-ward', 'Maternity Ward'),
        ('pediatric-ward', 'Pediatric Ward'),
        ('icu', 'ICU')
    ], validators=[DataRequired()])
    
    # Contact information
    telecom = StringField('Telecom (Phone/Email)', validators=[Optional(), Length(1, 200)])
    contact_person = StringField('Contact Person', validators=[Optional(), Length(1, 100)])
    contact_person_telecom = StringField('Contact Person Telecom', validators=[Optional(), Length(1, 100)])
    
    # Organizational structure - FIXED: Handle empty values
    part_of = SelectField('Part Of (Parent Location)', choices=[], validators=[Optional()])
    department = SelectField('Department', choices=[
        ('', 'Select Department'),
        ('administration', 'Administration'),
        ('emergency', 'Emergency'),
        ('surgery', 'Surgery'),
        ('pediatrics', 'Pediatrics'),
        ('maternity', 'Maternity'),
        ('cardiology', 'Cardiology'),
        ('neurology', 'Neurology'),
        ('oncology', 'Oncology'),
        ('orthopedics', 'Orthopedics'),
        ('radiology', 'Radiology'),
        ('laboratory', 'Laboratory'),
        ('pharmacy', 'Pharmacy'),
        ('outpatient', 'Outpatient'),
        ('inpatient', 'Inpatient')
    ], validators=[Optional()])
    
    # Additional information
    how_to_find = TextAreaField('How to Find', validators=[Optional()])
    use_for = TextAreaField('Use For', validators=[Optional()])
    
    submit = SubmitField('Save Location')
    
    def __init__(self, *args, **kwargs):
        super(LocationForm, self).__init__(*args, **kwargs)
        # Populate parent location choices - FIXED: Handle no locations case
        self.part_of.choices = [('', 'Select Parent Location')]
        try:
            locations = Location.query.filter_by(is_deleted=False).order_by(Location.name).all()
            self.part_of.choices += [
                (str(loc.id), f"{loc.code} - {loc.name}") 
                for loc in locations
            ]
        except:
            # Database might not be ready yet
            pass

        
class LocationSearchForm(FlaskForm):
    search = StringField('Search', validators=[Optional()])
    status = SelectField('Status', choices=[
        ('', 'All Statuses'),
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('suspended', 'Suspended')
    ], validators=[Optional()])
    type = SelectField('Type', choices=[
        ('', 'All Types'),
        ('hospital', 'Hospital'),
        ('clinic', 'Clinic'),
        ('pharmacy', 'Pharmacy'),
        ('laboratory', 'Laboratory')
    ], validators=[Optional()])
    submit = SubmitField('Search')

