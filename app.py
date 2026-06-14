from flask import Flask, render_template, request
from flask_socketio import SocketIO, send

app = Flask(__name__)
app.config['SECRET_KEY'] = 'mysecretkey'

socketio = SocketIO(app)


# Home Page
@app.route('/')
def home():
    return render_template('index.html')


# Chat Page
@app.route('/chat', methods=['POST'])
def chat():

    username = request.form['username']

    return render_template(
        'chat.html',
        username=username
    )


# Real-Time Message Handling
@socketio.on('message')
def handle_message(message):

    send(message, broadcast=True)


if __name__ == '__main__':
    socketio.run(app, debug=True)