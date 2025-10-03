from flask import Flask ,render_template

app = Flask (__name__)

@app.route("/")
def hello():
    return '<html><body><h1>Hello World!</h1></body></html>'


# # save this as app.py
# from flask import Flask

# app = Flask(__name__)

# @app.route("/")
# def hello():
#     return "Hello, World!"

@app.route('/user/<string:username>' , methods=['GET'])
def show_user_name(username):
    print ('type(username)=> ', type(username))
    return 'String => {}'.format(username)

@app.route('/user/<int:id>' ,methods=['GET'])
def show_user_id(id):
    print ('type(id)=> ', type(id))
    return 'INT => {}'.format(id)

@app.route('/user/<float:version>' ,methods=['GET'])
def show_user_version(version):
    print ('type(version)=> ', type(version))
    return 'Float => {}'.format(version)

@app.route('/appinfo')
def show_appifno():
   return '<html><body><h1>APPINFO</h1></body></html>'

@app.route('/htmlinfo')
def show_htmlifno():
   return render_template('home.html', text='shawn')

@app.route('/appinfo/appinfo')
def AppInfo():
    appio={
        'app_id' :'25.2555',
        'app_name': 'Flask'
    }
    return render_template('home.html', AppInfo=appio)

if __name__ =='__main__':
    app.run('0.0.0.0', debug=True)
