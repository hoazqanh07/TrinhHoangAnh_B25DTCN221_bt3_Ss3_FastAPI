from fastapi import FastAPI

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "status": "available books"
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "status": "available books",
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "status": "available books"
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "status":"borrowed books"
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019,
        "status":"borrowed books"
    }
]

@app.get('/book/statistics')
def get_statistics():
    cnt_borrow = 0
    cnt_available = 0
    for i in books:
        if i["status"] == "borrowed books":
            cnt_borrow += 1
        else:
            cnt_available += 1
            
    return{
        "total_books": len(books),
        "borrowed_books": cnt_borrow,
        "available_books": cnt_available
    }

@app.get('/book/categories')
def get_categories():
    list = []
    for i in books:
        if i["category"] not in list:
            list.append(i["category"])
    return{
        "categories": list
    }
    
@app.get('/book/latest')
def get_year_max():
    if not books:
        return{"message": "No books available"}
    max = 0 
    flag = None
    for i in books:
        if i['year'] > max:
            max = i['year']
            flag = i
    return flag