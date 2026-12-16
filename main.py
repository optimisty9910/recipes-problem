from collections import defaultdict

def most_varied(recipes):
  # Write your solution here!
  # create a dictionary where the key is the chef and value is a set of ingredients the chef use
  chef_ingredients = defaultdict(set)

  for _, chef, ingredients in recipes:
    for ingredient in ingredients:
      chef_ingredients[chef].add(ingredient)

#   print(chef_ingredients)

  # sort the chef_ingredients on the length of the ingredients set in descending order
  sorted_chef_ingredientss = sorted(chef_ingredients.items(), key=lambda item: len(item[1]), reverse=True)
#   print(sorted_chef_ingredientss)

  # retrive the top two chef with ingredients
  top_two = []
  top_two.append((sorted_chef_ingredientss[0][0], list(sorted(sorted_chef_ingredientss[0][1]))))
  top_two.append((sorted_chef_ingredientss[1][0], list(sorted(sorted_chef_ingredientss[1][1]))))

#   print(top_two)

  return top_two

recipes_1 = [
    ("Burrito", "Sam", ("Beef", "Cheese", "Tortilla")),
    ("Hot Dish", "Amy", ("Tater tots", "Chicken Cream", "Cheese", "Pepper")),
    ("Stew", "Xinting", ("Beef", "Onion", "Tomato", "Carrot")),
    ("Taco", "Sam", ("Tortilla", "Cheese", "Beef")),
    ("Chalupa", "Sam", ("Tortilla", "Beef", "Cheese")),
    ("Latkes", "Hallie", ("Potato", "Oil")),
    ("Pea Soup", "Xinting", ("Peas", "Onion", "Carrot", "Chicken Stock")),
]
assert most_varied(recipes_1) == [
    ("Xinting", ["Beef", "Carrot", "Chicken Stock", "Onion", "Peas", "Tomato"]), 
    ("Amy", ["Cheese", "Chicken Cream", "Pepper", "Tater tots"])
]

recipes_2 = [
    ("Latkes", "Hallie", ("Potato", "Oil")),
    ("Chalupa", "Sam", ("Tortilla", "Beef", "Cheese")),
]
assert most_varied(recipes_2) == [
    ("Sam", ["Beef", "Cheese", "Tortilla"]),
    ("Hallie", ["Oil", "Potato"])
]

print("All test cases passed!")
print("Finished early? Discuss time & space complexity.")