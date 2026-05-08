from marshmallow import Schema, fields, validate, ValidationError


class RegisterSchema(Schema):
    username = fields.Str(
        required=True,
        validate=[
            validate.Length(min=3, max=50),
            validate.Regexp(r"^[a-zA-Z0-9_]+$", error="Username must be alphanumeric with underscores only"),
        ],
    )
    email = fields.Email(required=True, validate=validate.Length(max=255))
    password = fields.Str(
        required=True,
        validate=validate.Length(min=6, max=128),
    )


class LoginSchema(Schema):
    email = fields.Email(required=True)
    password = fields.Str(required=True, validate=validate.Length(min=1))


register_schema = RegisterSchema()
login_schema = LoginSchema()
