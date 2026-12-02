boodschappen = {
    "winkel" : "jumbo",
    "plaats" : "Lommel",
    "product" : "fruitmand"
}

print(boodschappen["product"])


boodschappen["plaats"] = "Brussel"
print(boodschappen)


boodschappen["prijs"] = 15.00
print(boodschappen)


del boodschappen["winkel"]
print(boodschappen)
