import difflib

weather = input("What is the weather is it hot,cold or milde? ").lower().strip()

options = ["hot", "cold", "mild"]

similarity = difflib.get_close_matches(weather, options, n = 1, cutoff = 0.7)

if similarity:
    best_match = similarity[0]  

 
    if best_match == "hot":
        print("Wear shorts and a t-shirt.")

    elif best_match == "cold":
        print("Wear a hoodie and cargo pants.")

    elif best_match == "mild":
        print("Wear something that's a blend.")
    
else:
    print("I think you should wear what makes you comfortable.")