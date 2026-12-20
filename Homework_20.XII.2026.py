#რატომღაც ვერ მოვახერხე დაბეჭდვა
#სავარჯიშო 1
# from fastapi import FastAPI
#
# app = FastAPI()
#
# @app.get("/")
# def read_root():
#     return {"message": "ჩემი პირველი API მუშაობს!"}
#
#
# @app.get("/about-me")
# def about_me():
#     return {
#         "name": "ნინო",
#         "city": "თბილისი",
#         "hobbies": ["კითხვა", "ჭადრაკი", "პროგრამირება"],
#     }

#სავარჯიშო 2
# from fastapi import FastAPI
#
# app = FastAPI()
#
# @app.get("/square/{number}")
# def square(number: int):
#     return {"number": number, "square": number ** 2}
#
#
# @app.get("/is-even/{number}")
# def is_even(number: int):
#     return {"number": number, "is_even": number % 2 == 0}

# from fastapi import FastAPI, HTTPException, Query
#
# app = FastAPI()
#
# GREETINGS: dict[str, str] = {
#     "ka": "გამარჯობა",
#     "en": "Hello",
#     "de": "Hallo",
# }

#სავარჯიშო 3
# @app.get("/greet")
# def greet(
#     name: str = Query(..., min_length=1, description="მომხმარებლის სახელი"),
#     lang: str = Query("ka", description="ენის კოდი (ka, en, de)"),
# ):
#     normalized_lang = lang.lower()
#     if normalized_lang not in GREETINGS:
#         raise HTTPException(
#             status_code=400,
#             detail=f"ენა '{lang}' არ არის მხარდაჭერილი",
#         )
#
#     greeting_word = GREETINGS[normalized_lang]
#     return {"greeting": f"{greeting_word}, {name}!"}