from flask import Flask, request, render_template_string

app = Flask(__name__)

TEMPLATE = '''
<form method=post>
  <input name="expr" placeholder="Enter expression" />
  <input type="submit" value="Calculate" />
</form>
{% if result is not none %}<h2>Result: {{ result }}</h2>{% endif %}
'''

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        expr = request.form['expr']
        try:
            result = eval(expr)
        except Exception:
            result = "error"
    return render_template_string(TEMPLATE, result=result)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
