"""Builds docs/recipes.json: a 4 week rotating dinner menu plus a grocery list per week.
Week 1 is the original menu with its grocery list checked on Walmart.com on Nov 20, 2026.
Weeks 2 to 4 use the catalog below. Items with est=True were NOT checked on Walmart.com."""
import json, math, os, sys
here = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(here, "..", "docs", "recipes.json")
cur = json.load(open(path))
if "weeks" in cur:
    week1 = cur["weeks"][0]
else:
    week1 = {"days": cur["days"], "shop": cur["shop"]}

# key: (name, price, pack size in recipe units, section, est)
C = {
 "chicken": ("Perdue fresh boneless skinless chicken breast, 0.7 to 2.9 lb tray", 7.74, 24, "Meat and fish", False),
 "turkey": ("Marketside fresh ground turkey 93/7, 1 lb tray", 5.27, 16, "Meat and fish", False),
 "salmon": ("Marketside Atlantic salmon fillets, skin-on, 0.7 to 1.25 lb", 8.30, 16, "Meat and fish", False),
 "shrimp": ("Great Value frozen raw peeled shrimp, 12 oz bag", 6.76, 12, "Meat and fish", False),
 "sausage": ("Al Fresco sweet apple chicken sausage, 11 oz, 4 count", 5.34, 4, "Meat and fish", False),
 "cod": ("Frozen cod fillets, 12 oz bag", 7.50, 12, "Meat and fish", True),
 "broccoli": ("Broccoli crown, 1 each (priced by weight)", 1.83, 3, "Produce", False),
 "romaine": ("Romaine lettuce hearts, 3 count", 3.63, 12, "Produce", False),
 "greenbeans": ("Marketside fresh green beans, 12 oz", 2.58, 12, "Produce", False),
 "sweetpotato": ("Sweet potato, 1 each", 0.95, 1, "Produce", False),
 "potatoes": ("Petite potatoes, 1.5 lb bag", 4.12, 24, "Produce", False),
 "stirfry": ("Great Value stir fry vegetables, 20 oz bag (frozen)", 2.84, 6, "Produce", False),
 "bellpepper": ("Bell pepper, 1 each", 1.38, 1, "Produce", False),
 "zucchini": ("Zucchini, 1 each", 0.76, 1, "Produce", False),
 "tomato": ("Tomatoes on the vine, bag", 2.97, 5, "Produce", False),
 "onion": ("Yellow onion, 1 each", 0.81, 1, "Produce", False),
 "lemon": ("Lemon, 1 each", 0.68, 1, "Produce", False),
 "garlic": ("Garlic bulb, 1 each", 0.72, 10, "Produce", False),
 "asparagus": ("Fresh asparagus, 1 bunch (about 1 lb)", 3.48, 16, "Produce", True),
 "eggs": ("Large eggs, 12 count", 3.50, 12, "Dairy and eggs", True),
 "yogurt": ("Great Value plain nonfat Greek yogurt, 32 oz tub", 3.28, 40, "Dairy and eggs", False),
 "rice": ("Great Value long grain rice, 16 oz", 0.96, 0, "P", False),
 "quinoa": ("Great Value organic white quinoa, 16 oz", 3.44, 0, "P", False),
 "blackbeans": ("Great Value black beans, 15 oz can", 0.92, 0, "P", False),
 "kidney": ("Great Value dark red kidney beans, 15.5 oz can", 0.92, 0, "P", False),
 "crushed": ("Hunt's crushed tomatoes, 28 oz can", 2.27, 0, "P", False),
 "broth": ("Great Value reduced sodium chicken broth, 32 oz carton", 1.54, 0, "P", False),
 "salsa": ("Great Value thick and chunky salsa, 16 oz jar", 1.97, 0, "P", False),
 "taco": ("Great Value taco seasoning mix, 1 oz packet", 0.50, 0, "P", False),
 "chili": ("Great Value chili powder, 3 oz", 1.00, 0, "P", False),
 "paprika": ("Great Value paprika, 2.5 oz", 1.00, 0, "P", False),
 "soy": ("Great Value less sodium soy sauce, 15 fl oz", 1.73, 0, "P", False),
 "sesame": ("Imperial Dragon sesame oil, 5 fl oz", 3.32, 0, "P", False),
 "oil": ("Great Value extra virgin olive oil, 17 fl oz", 6.12, 0, "P", False),
 "pasta": ("Whole wheat penne, 16 oz box", 1.48, 0, "P", True),
}
LABEL = {"chicken":"chicken breast","turkey":"lean ground turkey","salmon":"salmon fillet","shrimp":"peeled shrimp","sausage":"chicken sausage link","cod":"cod fillet","broccoli":"broccoli florets","romaine":"romaine, chopped","greenbeans":"green beans","sweetpotato":"sweet potato","potatoes":"petite potatoes","stirfry":"stir fry vegetables","bellpepper":"bell pepper","zucchini":"zucchini","tomato":"tomato","onion":"onion","lemon":"lemon","garlic":"garlic clove","asparagus":"asparagus","eggs":"large eggs","yogurt":"plain Greek yogurt","rice":"cooked rice","quinoa":"cooked quinoa","blackbeans":"black beans, drained","kidney":"kidney beans, drained","crushed":"crushed tomatoes","broth":"chicken broth","salsa":"salsa","taco":"taco seasoning","chili":"chili powder","paprika":"paprika","soy":"low sodium soy sauce","sesame":"sesame oil","oil":"olive oil","pasta":"whole wheat penne, dry"}
CAT = {"Meat and fish":"Meat","Produce":"Produce","Dairy and eggs":"Dairy","P":"Pantry"}

def R(k, a, u=""):
    return {"n": LABEL[k], "a": a, "u": u, "c": CAT[C[k][3]], "k": k}

def day(key, name, title, time, cal, ings, steps):
    return {"key": key, "day": name, "title": title, "time": time, "cal": cal, "ingredients": ings, "steps": steps}

W2 = [
 day("mon","Monday","Chicken Fajita Bowls","30 min",410,
  [R("chicken",5,"oz"),R("bellpepper",0.5),R("onion",0.25),R("rice",0.5,"cup"),R("salsa",2,"tbsp"),R("chili",1,"tsp"),R("oil",1,"tsp")],
  ["Slice the chicken, pepper and onion into strips. Start the rice.","Toss the chicken with the chili powder and a pinch of salt.","Heat the oil in a pan. Cook the chicken 6 to 7 minutes, until it reaches 165. Move it to a plate.","Cook the pepper and onion in the same pan for 5 minutes. Serve over the rice with the chicken and salsa."]),
 day("tue","Tuesday","Garlic Shrimp with Zucchini Noodles","20 min",280,
  [R("shrimp",5,"oz"),R("zucchini",1.5),R("garlic",2),R("lemon",0.5),R("oil",1,"tsp"),R("paprika",0.5,"tsp")],
  ["Cut the zucchini into thin noodle strips. Mince the garlic.","Heat the oil, cook the garlic 30 seconds, then add the shrimp and paprika. Cook 2 to 3 minutes a side, until pink.","Add the zucchini and cook 2 minutes, just until it softens.","Squeeze the lemon over it and serve."]),
 day("wed","Wednesday","Turkey and Potato Skillet","30 min",420,
  [R("turkey",5,"oz"),R("potatoes",5,"oz"),R("bellpepper",0.5),R("onion",0.25),R("paprika",1,"tsp"),R("oil",1,"tsp")],
  ["Dice the potatoes small. Dice the pepper and onion.","Heat the oil and cook the potatoes with a pinch of salt for 10 minutes, stirring now and then.","Add the turkey, pepper, onion and paprika. Cook 8 to 10 minutes, until the turkey is cooked through and the potatoes are soft."]),
 day("thu","Thursday","Baked Cod with Roasted Asparagus","25 min",300,
  [R("cod",6,"oz"),R("asparagus",6,"oz"),R("lemon",0.5),R("garlic",1),R("oil",1,"tsp"),R("paprika",0.5,"tsp")],
  ["Heat the oven to 425. Thaw the cod if it is frozen.","Put the cod and asparagus on a sheet pan. Toss with the oil, minced garlic, paprika, salt and pepper.","Bake 12 to 15 minutes, until the cod flakes with a fork. Squeeze the lemon over it."]),
 day("fri","Friday","Chicken Sausage Penne with Zucchini","25 min",450,
  [R("sausage",1),R("pasta",2,"oz"),R("zucchini",0.5),R("crushed",0.5,"cup"),R("garlic",1),R("oil",1,"tsp")],
  ["Boil the pasta until just tender. Slice the sausage and zucchini.","Heat the oil, brown the sausage 3 minutes, then add the zucchini and garlic for 3 minutes.","Add the crushed tomatoes and simmer 5 minutes. Stir in the pasta."]),
 day("sat","Saturday","Chicken and Black Bean Soup","35 min",380,
  [R("chicken",4,"oz"),R("blackbeans",0.5,"cup"),R("broth",1.5,"cup"),R("salsa",3,"tbsp"),R("onion",0.25),R("chili",0.5,"tsp")],
  ["Dice the onion and cut the chicken into small pieces.","Simmer the broth, onion, chicken and chili powder 15 minutes, until the chicken reaches 165.","Add the beans and salsa and simmer 5 more minutes."]),
 day("sun","Sunday","Veggie Egg Fried Rice","20 min",420,
  [R("eggs",2),R("rice",0.75,"cup"),R("stirfry",1,"cup"),R("soy",1,"tbsp"),R("sesame",0.5,"tsp"),R("garlic",1)],
  ["Mince the garlic. Scramble the eggs in a hot pan and move them to a plate.","Cook the garlic and vegetables 4 to 5 minutes, until hot.","Add the rice and soy sauce and stir for 3 minutes. Fold the eggs back in and finish with the sesame oil."]),
]
W3 = [
 day("mon","Monday","Lemon Herb Salmon with Green Beans and Rice","25 min",460,
  [R("salmon",5,"oz"),R("greenbeans",4,"oz"),R("rice",0.5,"cup"),R("lemon",0.5),R("garlic",1),R("oil",1,"tsp")],
  ["Heat the oven to 400. Start the rice.","Put the salmon and green beans on a sheet pan. Toss with the oil, minced garlic, salt and pepper.","Bake 12 to 14 minutes, until the salmon flakes. Squeeze the lemon over it and serve with the rice."]),
 day("tue","Tuesday","Turkey Burger Lettuce Wraps with Sweet Potato Wedges","35 min",430,
  [R("turkey",5,"oz"),R("romaine",2,"cups"),R("sweetpotato",0.5),R("tomato",0.5),R("onion",0.25),R("paprika",0.5,"tsp"),R("oil",1,"tsp")],
  ["Heat the oven to 425. Cut the sweet potato into wedges, toss with half the oil and bake 25 minutes.","Mix the turkey with the paprika, salt and pepper. Shape it into a patty.","Cook the patty in the rest of the oil, about 5 minutes a side, until it reaches 165.","Wrap it in the romaine with sliced tomato and onion. Serve with the wedges."]),
 day("wed","Wednesday","Chicken and Broccoli over Quinoa","25 min",420,
  [R("chicken",5,"oz"),R("broccoli",1.5,"cups"),R("quinoa",0.5,"cup"),R("soy",1,"tbsp"),R("garlic",1),R("sesame",0.5,"tsp")],
  ["Start the quinoa. Cut the chicken into bite size pieces.","Cook the chicken in a hot pan 6 minutes, until it reaches 165.","Add the broccoli, minced garlic and a splash of water. Cover 3 minutes.","Stir in the soy sauce and sesame oil. Serve over the quinoa."]),
 day("thu","Thursday","Shrimp Taco Bowls","20 min",400,
  [R("shrimp",5,"oz"),R("blackbeans",0.25,"cup"),R("romaine",1.5,"cups"),R("tomato",0.5),R("salsa",2,"tbsp"),R("taco",0.5,"packet"),R("rice",0.5,"cup")],
  ["Start the rice. Chop the romaine and tomato.","Toss the shrimp with the taco seasoning. Cook in a hot pan 2 to 3 minutes a side, until pink.","Build the bowl with rice, beans, romaine, tomato and shrimp. Top with salsa."]),
 day("fri","Friday","Turkey Stuffed Bell Peppers","40 min",400,
  [R("turkey",4,"oz"),R("bellpepper",1),R("rice",0.25,"cup"),R("crushed",0.5,"cup"),R("onion",0.25),R("garlic",1),R("chili",0.5,"tsp")],
  ["Heat the oven to 375. Cut the pepper in half and remove the seeds.","Brown the turkey with the diced onion, garlic and chili powder. Stir in the rice and half the tomatoes.","Fill the pepper halves, pour the rest of the tomatoes over, cover with foil and bake 30 minutes."]),
 day("sat","Saturday","Chicken Sausage and Potato Skillet with Green Beans","30 min",440,
  [R("sausage",1),R("potatoes",5,"oz"),R("greenbeans",4,"oz"),R("onion",0.25),R("oil",1,"tsp"),R("paprika",0.5,"tsp")],
  ["Dice the potatoes small and slice the sausage and onion.","Cook the potatoes in the oil with a pinch of salt for 10 minutes.","Add the sausage, onion, green beans and paprika. Cook 8 more minutes, until the potatoes are soft."]),
 day("sun","Sunday","Sheet Pan Chicken and Sweet Potatoes","40 min",430,
  [R("chicken",5,"oz"),R("sweetpotato",0.5),R("broccoli",1,"cup"),R("oil",1,"tsp"),R("paprika",0.5,"tsp"),R("garlic",1)],
  ["Heat the oven to 425. Cube the sweet potato and give it a 10 minute head start on a sheet pan.","Toss the chicken and broccoli with the oil, paprika, minced garlic, salt and pepper. Add to the pan.","Bake 20 more minutes, until the chicken reaches 165."]),
]
W4 = [
 day("mon","Monday","Tomato Garlic Chicken over Quinoa","30 min",410,
  [R("chicken",5,"oz"),R("crushed",0.5,"cup"),R("garlic",2),R("zucchini",0.5),R("quinoa",0.5,"cup"),R("oil",1,"tsp")],
  ["Start the quinoa. Slice the chicken and zucchini and mince the garlic.","Cook the chicken in the oil 6 minutes, until it reaches 165. Add the garlic for 30 seconds.","Add the tomatoes and zucchini and simmer 8 minutes. Serve over the quinoa."]),
 day("tue","Tuesday","Turkey Chili Stuffed Sweet Potato","40 min",440,
  [R("turkey",4,"oz"),R("kidney",0.25,"cup"),R("crushed",0.5,"cup"),R("sweetpotato",1),R("chili",1,"tsp"),R("onion",0.25)],
  ["Heat the oven to 425. Poke the sweet potato and bake it 35 to 40 minutes.","Brown the turkey with the diced onion and chili powder. Add the beans and tomatoes and simmer 15 minutes.","Split the sweet potato and spoon the chili over it."]),
 day("wed","Wednesday","Garlic Shrimp Stir Fry over Rice","20 min",400,
  [R("shrimp",5,"oz"),R("stirfry",1.5,"cups"),R("rice",0.5,"cup"),R("soy",1,"tbsp"),R("sesame",0.5,"tsp"),R("garlic",1)],
  ["Start the rice. Mince the garlic.","Cook the shrimp and garlic in a hot pan 2 to 3 minutes a side. Move to a plate.","Cook the vegetables 4 to 5 minutes. Add the shrimp back with the soy sauce and sesame oil. Serve over the rice."]),
 day("thu","Thursday","Salmon Rice Bowl with Broccoli","25 min",470,
  [R("salmon",5,"oz"),R("broccoli",1.5,"cups"),R("rice",0.5,"cup"),R("soy",1,"tbsp"),R("garlic",1),R("sesame",0.5,"tsp")],
  ["Heat the oven to 400. Start the rice.","Put the salmon and broccoli on a sheet pan. Brush the salmon with soy sauce and minced garlic.","Bake 12 to 14 minutes. Serve over the rice and drizzle with the sesame oil."]),
 day("fri","Friday","Chicken Taco Salad","20 min",380,
  [R("chicken",5,"oz"),R("romaine",2,"cups"),R("blackbeans",0.25,"cup"),R("tomato",0.5),R("salsa",2,"tbsp"),R("yogurt",2,"tbsp"),R("taco",0.5,"packet")],
  ["Slice the chicken and toss it with the taco seasoning.","Cook in a hot pan 6 minutes, until it reaches 165.","Pile the romaine, beans and tomato in a bowl. Top with the chicken, salsa and a spoon of yogurt."]),
 day("sat","Saturday","Sausage and Veggie Soup","30 min",360,
  [R("sausage",1),R("broth",1.5,"cups"),R("zucchini",0.5),R("kidney",0.25,"cup"),R("crushed",0.25,"cup"),R("onion",0.25),R("garlic",1)],
  ["Slice the sausage and zucchini. Dice the onion and mince the garlic.","Brown the sausage and onion 4 minutes. Add the garlic, broth, tomatoes and beans.","Simmer 15 minutes, adding the zucchini for the last 5."]),
 day("sun","Sunday","Baked Chicken with Potatoes and Green Beans","40 min",440,
  [R("chicken",5,"oz"),R("potatoes",5,"oz"),R("greenbeans",4,"oz"),R("lemon",0.5),R("garlic",1),R("oil",1,"tsp")],
  ["Heat the oven to 425. Halve the potatoes and give them 10 minutes on a sheet pan with half the oil.","Add the chicken and green beans with the rest of the oil, minced garlic, salt and pepper.","Bake 20 more minutes, until the chicken reaches 165. Squeeze the lemon over it."]),
]

def shop(days):
    tot = {}
    for d in days:
        for i in d["ingredients"]:
            tot[i["k"]] = tot.get(i["k"], 0) + i["a"]
    secs = {}
    for k, used in tot.items():
        name, price, cap, sec, est = C[k]
        pantry = sec == "P"
        q = 1 if pantry else max(1, math.ceil(used / cap - 1e-9))
        sec_name = "Pantry (lasts many weeks)" if pantry else sec
        item = {"n": name + (" (price estimated)" if est else ""), "p": price}
        if q > 1: item["q"] = q
        secs.setdefault(sec_name, []).append(item)
    order = ["Meat and fish", "Produce", "Dairy and eggs", "Pantry (lasts many weeks)"]
    return [{"section": s, "items": secs[s]} for s in order if s in secs]

def strip_k(days):
    return days

weeks = [
 {"name": "Week 1", "days": week1["days"], "shop": week1["shop"]},
 {"name": "Week 2", "days": W2, "shop": shop(W2)},
 {"name": "Week 3", "days": W3, "shop": shop(W3)},
 {"name": "Week 4", "days": W4, "shop": shop(W4)},
]
out = {"store": cur.get("store", "Walmart"), "anchor": "2026-11-30", "weeks": weeks}
json.dump(out, open(path, "w"), indent=1)
for w in weeks:
    t = sum(i["p"] * i.get("q", 1) for s in w["shop"] for i in s["items"])
    print(w["name"], len(w["days"]), "dinners, grocery about $%.0f" % t)
