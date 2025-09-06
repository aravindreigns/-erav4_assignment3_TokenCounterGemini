from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    token_count = None
    input_text = ""
    if request.method == 'POST':
        input_text = request.form.get('text', '')
        # Tokenizer logic: split by space.
        # We filter out empty strings that can result from multiple spaces.
        tokens = [token for token in input_text.split(' ') if token]
        token_count = len(tokens)
    return render_template('index.html', token_count=token_count, input_text=input_text)

if __name__ == '__main__':
    app.run(debug=True)
