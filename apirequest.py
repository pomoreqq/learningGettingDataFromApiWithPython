import requests
import pandas as pd
baseurl = 'https://rickandmortyapi.com/api/'
endpoint = 'character'

def mainrequest(baseurl,endpoint, x):
    r = requests.get(baseurl+endpoint + f'?page={x}')
    return r.json()

def getpages(response):
    return response['info']['pages']

def parsejson(response):
    charlist = []
    for item in response['results']:
        character = { 
        'name':item['name'],
        'no_ep':len(item['episode'])
        }
        charlist.append(character)
    return  charlist

mainlist = []
data = mainrequest(baseurl,endpoint,1)

for x in range(1,getpages(data)+ 1):
    print(x)
    mainlist.extend(parsejson(mainrequest(baseurl,endpoint, x)))
  
df = pd.DataFrame(mainlist)

print(df.head(),df.tail())
