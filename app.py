from flask import Flask, render_template_string

app = Flask(__name__)

@app.route('/')
def hello():
    return render_template_string('''
    <html>
    <head>
        <title>Hello</title>
        <style>
            body {
                background: linear-gradient(135deg, #89f7fe 0%, #66a6ff 100%);
                height: 100vh;
                margin: 0;
                display: flex;
                justify-content: center;
                align-items: center;
                font-family: Arial, sans-serif;
            }
            .hello-box {
                background: rgba(255,255,255,0.8);
                padding: 40px 60px;
                border-radius: 20px;
                box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
                font-size: 2.5rem;
                color: #333;
            }
        </style>
    </head>
    <body>
        <div class="hello-box">Hello</div>
    </body>
    </html>
    ''')

if __name__ == '__main__':
    app.run(debug=True)
