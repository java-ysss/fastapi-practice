
from fastapi import FastAPI
from pydantic import BaseModel #役割は「データの形を定義して、自動でチェックする

app = FastAPI() #アプリ本体を作る インスタンス化に近い感覚

stocks_db = [ #app = FastAPI()の直後、関数の外に置かれている点がポイント 関数の外にあるから同じ1つのリストとしてアクセス出来る
        {"id" : 1,"name": "りんご","quantity": 100,"price":200},
        {"id" : 2,"name" : "バナナ","quantity" : 30,"price": 120}
]


class StockCreate(BaseModel): #自動的に「型チェック機能」 / Pydantic側が用意したクラスを継承

    name : str #「nameという項目は文字列(str)である必要がある」という宣言
    quantity : int #quantityに文字列("abc")が送られてきたら、FastAPIが自動的にエラーレスポンスを返してくれる
    price : int 



@app.get("/")# デコレータ 「/というURLに、ブラウザなどからGETリクエストが来たら、
#この下の関数を実行してね」という意味

def read_root(): #実行される関数。returnした中身(辞書)が自動的にJSON形式に変換されてレスポンスとして返る
    return {"message" : "Hello, FastAPI"}

# FastAPIは「URLとHTTPメソッド(GET/POSTなど)の組み合わせで分岐する」という違いがポイント

@app.get("/stocks")
def get_stocks():
    return stocks_db


@app.get("/stocks/{stock_id}") #{stock_id}という書き方が「ここに入る値は変数として受け取るよ」という意味

def get_stock(stock_id: int): 
    # URLの{stock_id}部分に入った値が、そのまま関数の引数stock_idとして渡されます。
    # : intは「型ヒント」で、「これは整数として扱ってね」とFastAPIに伝えています try/exceptがいらない
    for stock in stocks_db:
        if stock["id"] == stock_id: #search_stockと同じ
            return stock
        
    return {"error" : "商品が見つかりません"}


# getが「取得」なのに対し ↑、postは「新しいデータを送って作成する」という意味　↓

@app.post("/stocks/") #getが「取得」なのに対し、postは「新しいデータを送って作成する」という意味
def create_stock(stock: StockCreate): #引数stockの型をStockCreate(さっき作ったPydanticモデル) URLパスからではなく、リクエストボディからデータを受け取る
    
    new_id = len(stocks_db) + 1

    new_stock = {
        "id" : new_id,
        "name" : stock.name,
        "quantity" : stock.quantity,
        "price" : stock.price
    }

    stocks_db.append(new_stock)
    
    return {
        "message" : "在庫を追加しました",
        "data" : new_stock
    }

 