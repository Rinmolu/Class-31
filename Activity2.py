class Brazil():
    def capital(self):
        print("Brasilia is the capital of Brazil.")
    def language(self):
        print("Portugese is the official language of Brazil.")
class India():
    def capital(self):
        print("New Delhi is the capital of India.")
    def language(self):
        print("Hindi is the official language of India.")
objectBrazil = Brazil()
objectIndia = India()
for country in (objectBrazil,objectIndia):
    country.capital()
    country.language()
    
