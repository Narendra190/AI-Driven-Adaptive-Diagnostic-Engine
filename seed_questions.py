from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client["adaptive_test"]

questions = [
{
"question":"2x+3=7",
"options":["1","2","3","4"],
"correct_answer":"2",
"difficulty":0.3,
"topic":"Algebra",
"tags":["equation"]
},
{
"question":"5x=20",
"options":["2","3","4","5"],
"correct_answer":"4",
"difficulty":0.4,
"topic":"Algebra",
"tags":["equation"]
},
{
"question":"10% of 200",
"options":["10","20","30","40"],
"correct_answer":"20",
"difficulty":0.2,
"topic":"Arithmetic",
"tags":["percentage"]
},
{
"question":"sqrt(49)",
"options":["6","7","8","9"],
"correct_answer":"7",
"difficulty":0.2,
"topic":"Arithmetic",
"tags":["root"]
}
]

db.questions.insert_many(questions)

print("Questions inserted")