from flask_wtf import FlaskForm
from wtforms import StringField,PasswordField,SubmitField,SelectField,IntegerField,FileField,BooleanField
from wtforms.validators import DataRequired, length, ValidationError

from flask_wtf.file import FileRequired
class LoginForm(FlaskForm):
    username = StringField('Username',validators=[DataRequired()])
    password = PasswordField('Password',validators=[
        DataRequired(message="This field cant't be empty"),
        length(min=6, message="Password must be at least 6 characters long")
    ])
    remember_me = BooleanField('Remember Me')
    submit = SubmitField('Sign In')

    def validate_password(self,password):
        charts="!§$%&/()=?`@€#+"
        data=password.data
        letter=any(char.isalpha() for char in data)
        symbol=any(char in charts for char in data)
        number=any(char.isdigit() for char in data)



        if not (letter and symbol):
            raise ValidationError("Password must contain at least one letter and symbol")
        if not (letter and number):
            raise ValidationError("Password must contain at least one letter and number")
        if not (symbol and number):
            raise ValidationError("Password must contain at least one symbol and number")

        if not any(char.isalpha() for char in data):
            raise ValidationError("Password must contain at least one letter")
        if not any(char in charts for char in data):
            raise ValidationError("Password must contain at least one special character")
        if not any(char.isdigit() for char in data):
            raise ValidationError("Password must contain at least one number")