

# Create your views here.
from django.shortcuts import render, redirect
import openai
import json
import os
import requests
from bs4 import BeautifulSoup
from django.http.response import HttpResponse
from django.http import response
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib import auth
from django.contrib.auth.decorators import login_required
from cb_app.models import AllData as AllDataNew


def save_data_to_json(data, filename="company_brand.json"):
    """Save the given data to a JSON file."""
    with open(filename, 'w') as f:
        json.dump(data, f)

def load_data_from_json(filename="company_brand.json"):
    """Load data from a JSON file."""
    try:
        with open(filename, 'r') as f:
            data = json.load(f)
            return data
    except FileNotFoundError:
        return None  # File not found, return None
    
def save_markdown(data, filename="company_brand.md"):
    """Generate and save the company brand data to a Markdown file."""
    md_content = f"""# Company Brand Summary

    ## Niche
    {data['niche']}

    ## Solution Provided
    {data['Solutions']}

    ## Value Statement
    {data['value']}

    ## What Makes Our Company Different
    {data['different']}
       """
    with open(filename, 'w') as f:
        f.write(md_content)
    full_path = os.path.join(os.getcwd(), filename)
    print(f"Markdown file '{full_path}' has been created successfully.")




# if "company_brand" not in st.session_state:
#     st.session_state.company_brand = None
questions= """1) What is their name? 
2) How old are they? 
3) What is their gender? 
4) What is their location? 
5) what is their job title? 
6) What is their household income? 
7) Who else lives in the household? 
8) What is their relationship status? 
9) What is their education? 
10) What is their relationship status? 
11) What is their biggest fear? 
12) what are their interest and hobbies? 
13) What are their values? 
14) What motivates them? 
15) What discourages them? 
16) Who do they look up to? 
17) what do they think of themselves? 
18) What do they think of others? 
19) How to they want to be perceived by others? 
20) What kind of person do they want to be? 
21) What kind of relationship do they want? 
22) What contribution do they want to make? 
23) What kind of work do they want to do? 
24) How do they want to be remembered? 
25) What is their idea of success? 
26) What is their idea of failure? 
27) What would they do if they knew they couldn't fail? 
28) What obstacles are currently in their way? 
29) What is their biggiest challenge? 
30) What are their core beliefs? 
31) What is their biggst fear? 
32) What is their spirtual belief system? 
33) What is their political belief system? 
34) What is their view on money? 
35) How do they feel about taking risks? 
36) What is their decision-making process? 
37) How Do they like to receive information? 
38) How do they like to learn? 
39) What are their learning styles? 
40) What are their dominant personality traits? 
41) What is their communication style? 
42) what is their love language? 
43) what is their buying process? 
44) What is their though process when they make a purchase? 
45) What are their spending habits? 
46) How do they prefer to receive customer service? 
47) When do they like to purchase? 
48) What channels do they use when they are researching a purchase? 
49) What kind of marketing resonates with them? What brand messages do they prefer? 
50) What are the hot-button issues pushing them to make changes or look for options now? 
51) Aspirational Goals
52) Struggles and Pain Points
53) Tickle Points
54) Desired Result in Relation to your product/service
55) what makes them angry? 
56) what lies are they beliving? 
57) Where/who do they get  info from? 
58) Who else could solve this problem for them? 
59) Which product of yours are they perfect for? 
60) Why are the top 3 reasons they would buy from you? 
61) What was it like before they brought from you? 
62) What is it like after? """

Tree_of_belief_content = """Assignment: Please make me a list of buying beliefs that my clients would need to have in order to opt in or purchase based on the info you have above. I’d like these to focus on beliefs around the following categories. Write this in the voice of my ideal client… in first person."  

Why Me (personal reasons my ideal client would have for wanting the result I provide.)
Why This (Specific beliefs about the type of products I sell and why that type of product is a good solution.)
Why You (Specific beliefs around me as an expert and a coach and around my company.)
Why Now (Specific time based beliefs about what’s happening in the world or in their own life that helps to instill urgency) 
Why Not (Beliefs that specifically squish any objections.) 
Why Stay (Beliefs they would need to have in order to continue buying from us forever)
Why Worse (Why will my ideal client would be worse off if they don’t buy.) 
"""
Youtube_content_prompt = """Put them in a table with the headers: Belief Category, Belief, Tweet that Instills Belief, Video Topic, Title Idea #1, Title idea #2 , Intro hook, Video Description, Bullet Points to Cover in video, Question about video topic, barnum statement, snarky sarcastic tweet.

Things to keep in mind: 

Use the why me, why this, why you, why now, why not, and why stay beliefs and descriptions from above that you wrote earlier. 

The tweet should be something that I could share on twitter or short social media post on it’s own. It should be something that really hits home and provides an ah-ha for my ideal client. Don’t use quotation marks when you write this and limit your use of emojis. .

The title should be thumb stopping and grab attention making the viewer want to watch.

The intro hook should compel my ideal client to want to watch the whole video.  

The video description should be in PAS (Problem Agitate Solution) format. 

But, don’t include the words “Problem, Agitate, and Solution” in the description. 

The bullet points should be short so I can expand upon them later. Share them with a number in front of each like this… 1. (Bullet) 2. (Bullet) 3. (Bullet) 4. (Bullet) 5. (Bullet)

The question should be thought provoking and inspire conversation with potential clients around this video topic. 
"""

def scrape_website(url):
    """Scrape website content from the given URL."""
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')
        # Extracting text from the webpage; this might need adjustments
        # depending on the website's structure
        text = ' '.join(p.get_text() for p in soup.find_all('p'))
        return text
    except Exception as e:
        return f"An error occurred: {e}"
    

def summarize_text(question, text):
    """Summarize the given text to a specified maximum word length using OpenAI."""
    response = openai.chat.completions.create(
    model="gpt-4-1106-preview",  # or another suitable model
        messages=[
        {   "role": "system",
        "content" : "Act like a high level  marketer and sales expert withh a deep knowledge of human desires and what causes them to make purchasing decisions. Please answer the following questions with the avaliable information.",
            "role":"user",
        "content": f"Based on information {text}. {question}. ",
        
        }
    ]
    )
    return response.choices[0].message.content

def summarize_text_avatar(question):
    """Summarize the given text to a specified maximum word length using OpenAI."""
    response = openai.chat.completions.create(
    model="gpt-4-1106-preview",  # or another suitable model
        messages=[
        {   "role": "system",
        "content" : "Act like an experinced marketer and brand messaging expert with a deep knowledge of human desires and what causes them to make purchasing decisions. ",
            "role":"user",
        "content": f"{question}. Ensure to add both business and personal related attributes",
        
        }
    ]
    )
    return response.choices[0].message.content

def summarize_text_everygreen(question, brand_voice):
    """Summarize the given text to a specified maximum word length using OpenAI."""
    response = openai.chat.completions.create(
    model="gpt-4-1106-preview",  # or another suitable model
        messages=[
        {   "role": "system",
        "content" : "Act like a world renowned marketing and sales expert who has a deep understanding of human psychology and marketing.  ",
            "role":"user",
        "content": f"I’d like you to help me to craft compelling content that instills buying beliefs and encourages my client to want to buy from me.{question} need to answer the following use {brand_voice}. {Tree_of_belief_content}. Please share them in a table with the headers, Category, Belief and Belief Description. Please be sure to fill in each cell in the table. So each cell in the “Category” column should be completed.",
        
        }
    ]
    )
    return response.choices[0].message.content

def parse_table_to_list_of_dicts(table_text):
    lines = table_text.strip().split('\n')
    # Initialize headers and list_of_dicts outside of try block to ensure they are accessible
    headers = []
    list_of_dicts = []

    # Attempt to parse the headers
    try:
        headers = [header.strip() for header in lines[0].split('|') if header.strip()]
    except IndexError:
        print("Error parsing headers.")
        return list_of_dicts  # Return empty list or partial data as appropriate

    for line in lines[2:]:  # Skip the header and separator lines
        try:
            row_values = [value.strip() for value in line.split('|') if value.strip()]
            # Check if row_values length matches headers length
            if len(row_values) == len(headers):
                row_dict = {headers[i]: row_values[i] for i in range(len(headers))}
                list_of_dicts.append(row_dict)
            else:
                print(f"Skipping row due to mismatched length: {line}")
        except IndexError:
            print(f"Error processing line: {line}")

    return list_of_dicts

def summarize_youtube( tree_of_belief_content, promotional_item, brand_voice_content,):
    """Summarize the given text to a specified maximum word length using OpenAI."""
    response = openai.chat.completions.create(
    model="gpt-4-1106-preview",  # or another suitable model
        messages=[
        {   "role": "system",
        "content" : "Please act as a highly skilled youtube creator, with a deep knowledge of human desires. Make me a list of video topics that help to instill each of the beliefs in the table above. I'd like the titles to be thumb stopping, and really make my ideal client want to watch.",
            "role": "user", 
        "content":  f"Based on the informaiton provided {tree_of_belief_content}n. The product/service being promoted is {promotional_item}. Answer the following {Youtube_content_prompt} Please create this in one full table.",
        }
    ]
    )
    return response.choices[0].message.content


def rename_keys(data):
    renamed_data = []
    for item in data:
        new_item = {}
        for key, value in item.items():
            if key.find("#"):
                new_key = key.replace('#','')
            else:
                new_key = key
            new_key = new_key.replace(" ", "_")
            new_item[new_key] = value
        renamed_data.append(new_item)
    return renamed_data

@login_required(login_url='/')
def Home(req):
    home="shadow-bw-active text-gray-600 font-semibold"
    if req.method == "POST":
        name = req.POST.get('company')
        product_service = req.POST.get("product")
        website_url = req.POST.get("url")

        content = scrape_website(website_url) + " " + name + " " + product_service
        niche = summarize_text("the company niche is? Reply in a sales & marketing perspective in the tone of the company. Answer in one sentence", content)
        solutions = summarize_text("What are the solutions that the company offers? Reply in a sales & marketing perspective in the tone of the company. Answer in one sentence", content)
        value= summarize_text("We help xxx to xxx so that they xxx without . We do this using our (method). Reply in a sales & marketing perspective in the tone of the company. Answer in one sentence", content)
        different = summarize_text("What makes the company different from the competition? Reply in a sales & marketing perspective in the tone of the company. Answer in one sentence", content)         

        cookie = req.COOKIES.get('device')
        user = AllDataNew.objects.filter(user = cookie).first()
        if user != None:
            user0 = AllDataNew(id = user.id, name = name, product_in = product_service, url = website_url, niche = niche, solutions = solutions, value=value, different=different )
            user0.save(update_fields=['name', 'product_in', 'url', 'niche', 'solutions', 'value', 'different'])
            user0 = AllDataNew.objects.filter(user = cookie).first()
            return render(req, "cb_home.html",{'user':user0})
        else:
            user = AllDataNew(user=cookie, name = name, product_in = product_service, url = website_url, niche = niche, solutions = solutions, value=value, different=different)
            user.save()
            user0 = AllDataNew.objects.filter(user = cookie).first()
            return render(req, "cb_home.html",{'user':user0})
    else:
        user = req.COOKIES.get('device')
        if user != None:
            user_data = AllDataNew.objects.filter(user = user).first()
            if user_data != None:
                return render(req, "cb_home.html", {'home':home, 'user':user_data})
            else:
                return render(req, "cb_home.html")
        else:
            return render(req, "cb_home.html",)
        
@login_required(login_url='/')
def CBU(req):
    if req.method == "POST":
        niche = req.POST.get('niche')
        solutions = req.POST.get('solutions')
        value = req.POST.get('value')
        different = req.POST.get('different')
        user = req.COOKIES.get('device')
        user1 = AllDataNew.objects.filter(user = user).first()
        data_save = AllDataNew(id = user1.id, niche = niche, solutions = solutions, value = value, different = different)
        data_save.save(update_fields=['niche', 'solutions', 'value', 'different'])
        return redirect('/')

@login_required(login_url='/')   
def AvatorCreation(req):
    avatar="shadow-bw-active text-gray-600 font-semibold"
    user = req.COOKIES.get('device')
    user0 = AllDataNew.objects.filter(user = user).first()
    if req.method == "POST":
        client_avatar1 = req.POST.get('avatar')
        if user != None and user0 != None:
            value = user0.value
            client_avatar = summarize_text_avatar(f"Create a fictional ideal client avator based on my company and the information I've given you. The client is {client_avatar1}. The question you will need to answer are {questions}")
            avatar_narrative = summarize_text_avatar(f" write an in-depth avatar narrative in first person present tense about the client with the following avatar, {client_avatar}") 
            updated_value_proposition = summarize_text_avatar(f"Based on the client avatar{avatar_narrative} please update the value proposition{value}. Ensuring the target avator knows exactly why they should buy from the company. Value proposition statement:   I (help/support)    xxxx to xxxxx so that they xxxx without xxxxx. We do this using our xxxx (method). ")
            user_avatar = AllDataNew(id = user0.id, avatar_in = client_avatar1, avatar = client_avatar, narrative = avatar_narrative, proposition = updated_value_proposition)
            user_avatar.save(update_fields=['avatar_in', 'avatar', 'narrative', 'proposition'])
            user = req.COOKIES.get('device')
            user0 = AllDataNew.objects.filter(user = user).first()
            return render(req, 'cb_ac.html',{'user':user0, 'avatar':avatar} )
        else:
            user = req.COOKIES.get('device')
            user0 = AllDataNew.objects.filter(user = user).first()
            return render(req, 'cb_ac.html',{'user':user0, 'avatar':avatar})
    else:
        if user != None and user0 != None:
            return render(req, 'cb_ac.html', {'user':user0, 'avatar':avatar})
        else:
            return render(req, 'cb_ac.html', {'user':user0, 'avatar':avatar})

@login_required(login_url='/')
def AvatorCreationUpdate(req):
    if req.method == "POST":
        avatar = req.POST.get('avatar')
        narrative = req.POST.get('narrative')
        proposition = req.POST.get('proposition')
        user = req.COOKIES.get('device')
        user1 = AllDataNew.objects.filter(user = user).first()
        save_data = AllDataNew(id=user1.id, avatar=avatar, proposition=proposition, narrative=narrative)
        save_data.save(update_fields=['avatar', 'narrative', 'proposition'])
        return redirect('/avatorcreation/')

@login_required(login_url='/')       
def BrandVoice(req):
    brand="shadow-bw-active text-gray-600 font-semibold"
    if req.method == "POST":
        user = req.COOKIES.get('device')
        user1 = AllDataNew.objects.filter(user = user).first()
        content = user1.niche + user1.solutions + user1.value + user1.different + user1.proposition
        brand_voice = summarize_text_avatar(f" Based on the information provided write the brand voice, {content}")
        data_save = AllDataNew(id=user1.id, brandvoice=brand_voice)
        data_save.save(update_fields=['brandvoice'])
        return render(req, 'cb_brandvoice.html', {'user':user1, 'brand':brand})
    else:
        user = req.COOKIES.get('device')
        user1 = AllDataNew.objects.filter(user = user).first()
        return render(req, 'cb_brandvoice.html',{'user':user1, 'brand':brand})

@login_required(login_url='/')
def BrandVoiceUpdate(req):
    if req.method == "POST":
        user = req.COOKIES.get('device')
        user1 = AllDataNew.objects.filter(user = user).first()
        brand_voice = req.POST.get('brand_voice')
        data_save = AllDataNew(id=user1.id, brandvoice=brand_voice)
        data_save.save(update_fields=['brandvoice'])
        return redirect('/brandvoice/')

@login_required(login_url='/')
def Everygreen(req):
    everygreen="shadow-bw-active text-gray-600 font-semibold"
    if req.method == "POST":
        user = req.COOKIES.get('device')
        user1= AllDataNew.objects.filter(user=user).first()
        brand_voice = user1.brandvoice
        product_service = req.POST.get('product_service')
        Tree_of_belief_result = summarize_text_everygreen(f" This month I'm promoting, {product_service}", brand_voice)
        save_data = AllDataNew(id=user1.id, product = product_service, tree = Tree_of_belief_result)
        save_data.save(update_fields=['product', 'tree'])
        user1= AllDataNew.objects.filter(user=user).first()
        table_text = user1.tree
        table = parse_table_to_list_of_dicts(table_text)
        table1 = rename_keys(table)
        table3 = 'None'
        return render(req, 'cb_everygreen.html', {'user':table1, 'user1':user1,  'table3':table3, 'everygreen':everygreen})
    else:
        user = req.COOKIES.get('device')
        user1= AllDataNew.objects.filter(user=user).first()
        user2= AllDataNew.objects.filter(user=user).first()
        if user1 != None:
            table_text = user1.tree

            if table_text != None:
                table = parse_table_to_list_of_dicts(table_text)
                table1 = rename_keys(table)
            else:
                table1="None"

            social = user1.social
            if social != None:
                table2 = parse_table_to_list_of_dicts(social)
                table3 = rename_keys(table2)
                return render(req, 'cb_everygreen.html', { 'user1':user2, 'user':table1, 'table3':table3, 'everygreen':everygreen})
            else:
                table3 = "None"
                return render(req, 'cb_everygreen.html', { 'user1':user2, 'user':table1, 'table3':table3, 'everygreen':everygreen})
        else:
            belief = "None"
            user2 = "None"
            table1 = 'None'
            table3 = 'None'
            return render(req, 'cb_everygreen.html',{'belief':belief,'user1':user2, 'user':table1, 'table3':table3, 'everygreen':everygreen })

@login_required(login_url='/')        
def EverygreenSocial(req):
    if req.method == "POST":
        user = req.COOKIES.get('device')
        user1= AllDataNew.objects.filter(user=user).first()
        brand_voice = user1.brandvoice
        social = summarize_youtube(brand_voice, user1.product, user1.tree)
        save_data = AllDataNew(id=user1.id,  social = social)
        save_data.save(update_fields=['social'])
        return redirect('/everygreen/')



def SignIn(req):
    if req.method == "POST":
        username = req.POST.get('email')
        password = req.POST.get('password')
        x=authenticate(req, username = username, password = password)
        if x is None:
            mass="Wrong username and password"
            return render(req, "auth/signin.html", {'mass':mass})
        elif x.is_superuser:
            login(req,x)
            return redirect('/userlist/')
        else:
            login(req,x)
            return redirect('/companybrand/')

    else:
        return render(req, "auth/signin.html")

def SignUp(req):
    if req.method == "POST":
        user = req.POST.get('email')
        password = req.POST.get('password')
        re_password = req.POST.get('re_password')
        if password == re_password:
            user_find = User.objects.filter(username = user).first()
            if user_find is None:
                newuser=User.objects.create_user(username=user, password=password)
                newuser.save()
                # add_user = AllDataNew(user = user, ext0 = 'Pending')
                # add_user.save()
                return redirect('/')
            else:
                mass="User Name already Exsit"
                return render(req, "auth/signup.html", {'mass':mass})
        else:
            mass= "Password and Re-password not Same."
            return render(req, "auth/signup.html", {'mass':mass})
    else:
        return render(req, "auth/signup.html")
    