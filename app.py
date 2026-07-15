from flask import Flask, send_from_directory
from GameEngine import Game

app = Flask(__name__)
game = Game()

@app.route("/")
def home():
    return send_from_directory("static", "index.html")

@app.route("/icon")
def icon():
    return send_from_directory("static", "icon.svg")

@app.route("/game/get-territories")
def getTerritories():
    territories = game.getTerritories()

    ret = []
    for t in territories:
        ret.append(t.getJSON())
   
    return ret
    

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)











