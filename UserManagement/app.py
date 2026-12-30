from flask import Flask,render_template
from flask_sqlalchemy import SQLAlchemy
from flask_restful import Api,abort,reqparse,Resource,fields,marshal_with
# app
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:kittu@localhost:3306/usermanagement'
# db
db = SQLAlchemy(app)
api = Api(app)
# validation
req_args=reqparse.RequestParser()
req_args.add_argument("username",type=str,required=True,help="Please enter your username")
req_args.add_argument("email",type=str,required=True,help="Please enter your email")
# model
class UserModel(db.Model):
     id = db.Column(db.Integer,primary_key=True)
     username=db.Column(db.String(180),nullable=False)
     email = db.Column(db.String(260),nullable=False)
     
# response results
userFileds = {
     'id':fields.Integer,
     'username':fields.String,
     'email': fields.String
}

# to get all users and to create user
class Users(Resource):
     @marshal_with(userFileds)
     def post(self):
          args=req_args.parse_args()
          user = UserModel(
               username=args['username'],
               email = args['email']
          )
          db.session.add(user)
          db.session.commit()
          return user,201
     # get all users
     @marshal_with(userFileds)
     def get(self):
          users = UserModel.query.all()
          return users,200
     
# get user by id ,delete by id ,update by id
class User(Resource):
     @marshal_with(userFileds)
     def get(self,id):
          user = db.session.get(UserModel,id)
          if not user:
               abort(404,message="User not found")
          return user,200
     # update user
     @marshal_with(userFileds)
     def patch(self, id):
          args = req_args.parse_args()
          user = db.session.get(UserModel, id)
          if not user:
               abort(404, message="User not found")
          user.username = args['username']
          user.email = args['email']
          db.session.commit()
          return user
     @marshal_with(userFileds)
     def delete(self,id):
          user = db.session.get(UserModel,id)
          if not user:
               abort(404,message="Usernot found")
          db.session.delete(user)
          db.session.commit()
          return {'User':"Delete successfully"}
     
api.add_resource(Users,'/api/users/')
api.add_resource(User,'/api/users/<int:id>')
@app.route('/')
def home():
     return render_template('index.html')

# tables
with app.app_context():
     db.create_all()
if __name__ =="__main__":
     app.run(debug=True)