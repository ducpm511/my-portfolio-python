from flask import Flask, render_template

app = Flask(__name__)
@app.route('/')
def home():
    dev_name = "Best Champer"
    dev_title = "Lập trình viên"
    # my_skills = ["Lập trình Scratch", "Python cơ bản", "Python nâng cao", "Lập trình Web", "Lập trình Mobile", "Lập trình Game"]
    my_skills = [
        {
            "skill_name": "Lập trình Scratch",
            "description": "Lập trình Scratch là một ngôn ngữ lập trình trực quan được thiết kế để giúp trẻ em và người mới bắt đầu học lập trình.",
            "percentage": 80,
            "step": 1,
            'certificate': ''
        },
        {
            "skill_name": "Lập trình Python cơ bản",
            "description": "Python là một ngôn ngữ lập trình phổ biến, dễ học và có ứng dụng rộng rãi trong nhiều lĩnh vực.",
            "percentage": 70,
            "step": 2,
            "certificate": ''
        },
        {
            "skill_name": "Lập trình Python nâng cao",
            "description": "Python là một ngôn ngữ lập trình phổ biến, dễ học và có ứng dụng rộng rãi trong nhiều lĩnh vực.",
            "percentage": 85,
            "step": 3,
            "certificate": 'docs/python-nang-cao-cert.pdf'
        },
        {
            "skill_name": "Lập trình Web",
            "description": "Lập trình Web là quá trình tạo ra các trang web và ứng dụng web tương tác.",
            "percentage": 90,
            "step": 4,
            "certificate": ''
        }
    ]
    return render_template('index.html', name=dev_name, title=dev_title, skills=my_skills)

@app.route('/projects')
def projects():
    return 'This is the projects page.'

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True)

    
    
