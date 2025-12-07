from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('HomePageScreen.html')

@app.route('/history')
def history():
    return render_template('HistoryScreen.html')

@app.route('/barangay')
def barangay():
    return render_template('BarangayScreen.html')

@app.route('/map')
def map_view():
    return render_template('MapScreen.html')

@app.route('/hotlines')
def hotlines():
    return render_template('HotlinesScreen.html')

@app.route('/chatbot')
def chatbot():
    return render_template('Chatbot.html')

@app.route('/admin')
def admin():
    return render_template('admin.html')

@app.route('/report/new')
def new_report():
    return render_template('ReportsScreen.html')

@app.route('/news')
def news():
    return render_template('NewsScreen.html')


if __name__ == '__main__':
    app.run(debug=True)
