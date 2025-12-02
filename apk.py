from flask import Flask, request , redirect , url_for , session , Response
apk = Flask(__name__)
apk.secret_key="supersecret"


@apk.route("/",methods=["GET","POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username =="admin" and password =="12345678":
            session["user"] = username
            return redirect(url_for("welcome"))
        else:
            return Response("In-valid credentials. Try again", mimetype="text/plain")#what type of the response do you want to display by default it return the html
    return '''
           <h2>login Page</h2>
           <form method="POST">
           Username: <input type="text" name="username"><br><br>
           password:<input type ="password" name="password"><br>
           <input type="submit" value="Login">
           </form>



'''
# after login welcome page
@apk.route("/welcome")
def welcome():
    if "user"in session:
     return f'''
    <h2>welcome,{session["user"]}!</h2>
    <a href={url_for('logout')}>logout</a> 

'''
    return redirect(url_for("login"))
@apk.route("/logout")
def logout():
    session.pop("user" ,None)
    return redirect(url_for("login"))





if __name__=="__main__":
    apk.run(debug=True)

