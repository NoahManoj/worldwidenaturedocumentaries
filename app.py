from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Route for your main Unblocked Games dashboard
@app.route('/')
def home():
    return render_template('index.html')

# NEW: Route that handles your game page link
@app.route('/rivalsgame')
def rivals_game():
    return render_template('rivals.html') # This matches your new file name
@app.route('/sumo')
def sumo_game():
    return render_template('sumo.html')
@app.route('/brawlstars')
def brawlstars_game():
    return render_template('brawlstars.html')
@app.route('/clashroyale')
def clashroyale_game():
    return render_template('clashroyale.html')
@app.route('/chess')
def chess_game():
    return render_template('chess.html')
@app.route('/dontblink')
def dont_blink_game():
    return render_template('dontblink.html')
@app.route('/bloxfruits')
def bloxfruits_game():
    return render_template('bloxfruits.html')
@app.route('/ncf')
def ncf_game():
    return render_template('ncf.html')
@app.route('/wordle')
def wordle_game():
    return render_template('wordle.html')
@app.route('/aiscrolling')
def aiscrolling_game():
    return render_template('aiscrolling.html')
@app.route('/credits')
def view_credits():  
    return render_template('credits.html')
if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
