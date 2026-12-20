from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return 'Всем привет! Меня зову Даниил и в этом блоге я буду рассказывать о разных механниках популярных игр и не только.'

app.run(debug=True)
