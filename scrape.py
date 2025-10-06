import requests # allows us to initially download html
from bs4 import BeautifulSoup #use html and gather data
import pprint

res = requests.get('https://news.ycombinator.com/')
soup = BeautifulSoup(res.text, 'html.parser')
titleline = soup.select('.titleline') #Titles + links
score = soup.select('.score') #Upvotes

def create_cutom_hn(titeline, score):
	news_feed = []
	for index, item in enumerate(titeline):
		title = titleline[index].getText()
		link = titleline[index].a.get('href', None) #None just incase
		if score[index].getText() == None:
			upvotes = 0
		upvotes = int(score[index].getText().replace(' points', ''))
		if upvotes > 100:
			news_feed.append({'title' : title, 'link' : link, 'upvotes' : upvotes})
	return sort_by_highest(news_feed)

def sort_by_highest(news_feed):
	return sorted(news_feed, key= lambda k:k['upvotes'], reverse = 1)#how to sort by key in a dict

pprint.pprint(create_cutom_hn(titleline, score))

