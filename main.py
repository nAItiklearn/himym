from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles



app =FastAPI()

templates= Jinja2Templates(directory="templates")

app.mount("/static", StaticFiles(directory="static"), name="static")
#dummy data
posts: list[dict] = [
    {
        "id":1,
        "author": "Naitik",
        "title": "this is the coolest website for himym",
        "content": "so cool",
        "date_created": "july 15 , 2009",
    },  
    {
            "id":2 ,
            "author": "shrusti",
            "title": "this is the coolest website for himym",
            "content": "so peak",
            "date_created": "june 30th , 2008",
        },
]

@app.get("/", include_in_schema= False)
##Its lwk good to hide the html responses because they are for human interactions and not for api docs , so we can hide from /docs using inc_in_schema=False
def home(request:Request):
    return templates.TemplateResponse(request,"home.html",{"posts":posts})

@app.get("/api/posts")
def get_posts( ):
    return posts