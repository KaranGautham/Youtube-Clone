from flask import Flask, render_template

app = Flask(__name__)

# Sample video data to simulate a backend
videos = [
    {
        "id": 1,
        "title": "Building a Premium Website from Scratch",
        "thumbnail": "static/images/KG.jpg",
        "channel": "CodeMaster",
        "channel_avatar": "https://api.dicebear.com/7.x/avataaars/svg?seed=CodeMaster",
        "views": "1.2M",
        "time_ago": "2 days ago"
    },
    {
        "id": 2,
        "title": "10 Mind-Blowing Python Tricks",
        "thumbnail": "static/images/thumb2.jpg",
        "channel": "PythonNinja",
        "channel_avatar": "https://api.dicebear.com/7.x/avataaars/svg?seed=PythonNinja",
        "views": "850K",
        "time_ago": "5 hours ago"
    },
    {
        "id": 3,
        "title": "Aesthetic UI/UX Design Trends 2026",
        "thumbnail": "static/images/thumb3.jpg",
        "channel": "DesignPro",
        "channel_avatar": "https://api.dicebear.com/7.x/avataaars/svg?seed=DesignPro",
        "views": "450K",
        "time_ago": "1 week ago"
    },
    {
        "id": 4,
        "title": "Relaxing Lofi Beats for Coding",
        "thumbnail": "static/images/thumb4.jpg",
        "channel": "ChillRadio",
        "channel_avatar": "https://api.dicebear.com/7.x/avataaars/svg?seed=ChillRadio",
        "views": "3.5M",
        "time_ago": "1 month ago"
    },
    {
        "id": 5,
        "title": "Deploying Flask Applications Simply",
        "thumbnail": "static/images/thumb1.jpg",
        "channel": "DevOpsDaily",
        "channel_avatar": "https://api.dicebear.com/7.x/avataaars/svg?seed=DevOpsDaily",
        "views": "120K",
        "time_ago": "3 days ago"
    },
    {
        "id": 6,
        "title": "Understanding Machine Learning in 10 Minutes",
        "thumbnail": "static/images/thumb2.jpg",
        "channel": "AI Explained",
        "channel_avatar": "https://api.dicebear.com/7.x/avataaars/svg?seed=AI",
        "views": "2.1M",
        "time_ago": "2 weeks ago"
    }
]

@app.route('/')
def home():
    return render_template('index.html', videos=videos)

if __name__ == '__main__':
    app.run(debug=True)
