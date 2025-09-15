from flask import Flask, render_template, request, send_file
import pyttsx3
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/speak', methods=['POST'])
def speak():
    text = request.form['text']
    save_option = request.form.get('save_option') == 'on'
    
    engine = pyttsx3.init()
    engine.setProperty('rate', 100)
    engine.setProperty('volume', 1.0)
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)  # [0] for male, [1] for female

    if save_option:
        filename = "static/output.mp3"
        engine.save_to_file(text, filename)
        engine.runAndWait()
        return send_file(filename, as_attachment=True)
    else:
        engine.say(text)
        engine.runAndWait()
        return render_template('index.html', message="✅ Speech played successfully!")

if __name__ == '__main__':
    app.run(debug=True)
