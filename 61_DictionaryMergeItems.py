firstDictionary = {
    "Rohan":100,
    "Nehal": 20
}

secondDictionary = {
    "Roshan": 80,
    "Kanha": 50
}

finalDictionary = {**firstDictionary, **secondDictionary}

print("Final Dictionary ", finalDictionary)

finalUnionDictionary = firstDictionary | secondDictionary

print("Final Union Dictionary ", finalUnionDictionary)