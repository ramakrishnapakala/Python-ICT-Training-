from flask import Flask,render_template,redirect,session,flash,request
# app creation
app = Flask(__name__)
app.secret_key='Onepiece'
# routes
@app.route('/')
def home():
     return  render_template('login.html')
@app.route('/login',methods=['POST'])
def login():
     username = request.form.get('username')
     password = request.form.get('password')
     if username == 'kittu' and password == '1234':
          session['username'] =username
          flash('Login Successfully','success')
          return redirect('/dashboard')
     flash('Invalid username and password')
     return redirect('/')

@app.route('/dashboard')
def dashboard():
     students=[
          {"name":"kittu","age":25,"course":"python","marks":36},
          {"name":"rk","age":25,"course":"javascript","marks":21},
          {"name":"akhil","age":26,"course":"java","marks":14},
     ]
     if 'username' in session:
          return render_template('dashboard.html',students=students)
     flash('please login first','error')
     return redirect('/')
@app.route('/logout')
def logout():
     session.clear()
     flash('logout successfully','success')
     return redirect('/')
'''
# variable rules 
@app.route("/about/<name>")
def about(name):
     return f"<h1>Welcome about page Mr.{name}</h1>"
@app.route('/contact/<int:id>')
def contact(id):
     return f"<h4>student id:{id}</h4>"
# url building (url_for)
@app.route('/show')
def show():
     id=1001
     return redirect( url_for('contact',id=id))'''
# to run flask application
if __name__=="__main__":
     app.run(debug=True)