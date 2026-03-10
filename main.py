from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from steam_requests import get_top_games

app = FastAPI()


@app.get("/", response_class=HTMLResponse)
def home():

    games = get_top_games()

    html = """
    <html>
    <head>
    <title>Steam Top Games</title>

    <style>

    body{
        background:#171a21;
        font-family:Arial;
        color:white;
        text-align:center;
    }

    h1{
        margin-top:40px;
    }

    .container{
        display:flex;
        flex-wrap:wrap;
        justify-content:center;
        gap:20px;
        margin-top:40px;
    }

    .card{
        background:#708090;
        width:300px;
        border-radius:10px;
        overflow:hidden;
        transition:0.2s;
    }

    .card:hover{
        transform:scale(1.05);
    }

    img{
        width:100%;
    }

    .info{
        padding:15px;
    }

    .players{
        color:#DCDCDC;
    }

    .price{
        margin-top:10px;
        font-weight:bold;
    }

    a{
        text-decoration:none;
        color:white;
    }

    </style>

    </head>

    <body>

    <h1>🎮 Top Jogos da Steam</h1>

    <div class="container">
    """

    for game in games:

        html += f"""
        <a href="{game['link']}" target="_blank">
        <div class="card">

        <img src="{game['image']}">

        <div class="info">

        <h3>{game['name']}</h3>

        <p class="players">👥 {game['players']} jogadores</p>

        <p class="price">💰 {game['price']}</p>

        </div>

        </div>
        </a>
        """

    html += """
    </div>

    </body>
    </html>
    """

    return html