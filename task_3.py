world_champions = {
    2002: 'Бразилия',
    2006: 'Италия',
    2010: 'Испания',
    2014: 'Германия',
    2018: 'Франция',
}

world_champions[2022]='Аргентна'

for champions in world_champions.keys():
    print(str(champions) + '-' + world_champions[champions])
#print(world_champions)
country = 'Италия'
if country in world_champions.values():
    print('Италия cтановилась чемпионом мира по футболу в 21 веке!') 
else:
    print('Италия не выигрывала чемпионат мира по футболу в 21 веке.')
