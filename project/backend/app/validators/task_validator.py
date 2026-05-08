from marshmallow import Schema, fields, validate


class CreateTaskSchema(Schema):
    title = fields.Str(required=True, validate=validate.Length(min=1, max=255))
    description = fields.Str(load_default="", validate=validate.Length(max=5000))


class UpdateTaskSchema(Schema):
    title = fields.Str(validate=validate.Length(min=1, max=255))
    description = fields.Str(validate=validate.Length(max=5000))
    completed = fields.Bool()


create_task_schema = CreateTaskSchema()
update_task_schema = UpdateTaskSchema()
