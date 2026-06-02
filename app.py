from flask import Flask,render_template,request
from google import genai
from dotenv import load_dotenv
import os
from urllib3.util import url

load_dotenv()

key = os.getenv("gemini_api_key")
app = Flask(__name__)

@app.route('/',methods=['GET','POST'])
def index():

    if request.method == 'GET':
        return render_template('index.html')
    elif request.method == 'POST':

        n1=request.form.get('inp1')
        n2=request.form.get('inp2')
        n3=request.form.get('inp3')
        n4=request.form.get('inp4')
        n5=request.form.get('inp5')
        n6=request.form.get('inp6')
        n7=request.form.get('inp7')

        client = genai.Client(api_key=key)

        response = client.models.generate_content(
            model="gemini-3.5-flash", contents=f"hi I am {n1}, i want you to recommend"
                                               f"{n2} {n5} on {n3} with good imdb ratings"
                                               f"my language choice is {n4}"
                                               f"it will be of {n6} type and release year will be"
                                               f"{n7} give summary of each output and give output"
                                               f"in html format dont add extra information"

        )
        print(response.text)
        return render_template('result.html',result=response.text)

app.run(debug=True)