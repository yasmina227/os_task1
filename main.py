from flask import Flask;

main = Flask(__name__)

PORT = 8080
HOST ="0.0.0.0"

@main.route("/")
def home():
    return "Hello Vistor"

if __name__ == "__main__":
    print("App started successfully")
    main.run(host=HOST,port = PORT)