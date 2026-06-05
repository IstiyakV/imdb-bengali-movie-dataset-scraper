try:
    from BeautifulSoup import BeautifulSoup
except ImportError:
    from bs4 import BeautifulSoup
from tqdm import tqdm
from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
import urllib.request
import csv
import time


import warnings
warnings.filterwarnings("ignore")

def getContentByStartPage(start):
    url = 'https://www.imdb.com/search/title/?title_type=feature&languages=bn&sort=alpha,asc&start='+start+'&ref_=adv_nxt'
    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    driver = webdriver.Chrome(options=options,executable_path=r'driver/chromedriver85.exe')
    driver.get(url)
    rr = 9000
    for i in range(1,int(rr/100)):
        scroll = "window.scrollTo(0,(document.body.scrollHeight/100)*"+str(i)+")"
        driver.execute_script(scroll)
        time.sleep(1)
    timeout = 60
    WebDriverWait(driver, timeout)
    return driver.page_source;




def getAllInfoFromHTML(html):
    soup = BeautifulSoup(html)
    allMovies = soup.findAll('div', attrs={'class' : ['lister-item',' mode-advanced']})
    movieNames=[]
    movieIds=[]
    movieYears= []
    movieGenres= []
    imageUrls = []
    imageIds = []
    for movie in allMovies:
        lister_item_header = movie.find('h3', attrs={'class' : 'lister-item-header'})
        title = lister_item_header.find('a')['href']
        name = lister_item_header.find('a').contents[0]
        try:
            year = lister_item_header.find('span', attrs={'class': 'lister-item-year'}).contents[0]
        except:
            year = "0000"

        try:
            genre = movie.find('span', attrs={'class': 'genre'}).contents[0]
        except:
            genre="none"
        # if genre =="none":
        #     continue
        id = title.split('/')[2]
        no_image="https://m.media-amazon.com/images/G/01/imdb/images/nopicture/67x98/film-2500266839._CB466680099_.png"
        image_div= movie.find('div',attrs={'class' : 'lister-item-image'})
        image_id = image_div.find('img', attrs={'class' : 'loadlate'})['src']
        if image_id==no_image:
            continue
        image_source = image_id.split('@')[0] + "@._V1_.jpg"
        try:
            urllib.request.urlretrieve(image_source, 'images/' + id + ".jpg")
        except:
            continue
        movieNames.append(name)
        movieIds.append(id)
        movieYears.append(year[1:(len(year)-1)])
        movieGenres.append(genre.replace('\n','').strip())
        imageUrls.append(image_source)
        imageIds.append(id+".jpg")
        # break

    # print(movieNames,movieIds,movieYears,movieGenres,imageUrls)
    return movieNames,movieIds,movieYears,movieGenres,imageUrls,imageIds



total_movies = 4174
per_page = 50
total_pages = int(total_movies/per_page)
myData = []
for start in tqdm(range(1,total_pages)):
    nStart = start
    if start != 1:
        nStart=((start-1)*per_page)+1
    chtml = getContentByStartPage(str(nStart))
    movieNames,movieIds,movieYears,movieGenres,imageUrls,imageIds=getAllInfoFromHTML(chtml)
    tempDATA=[]
    for i in range(0,len(movieNames)):
        data = [str(movieNames[i]),str(movieIds[i]),str(movieYears[i]),str(movieGenres[i]),str(imageUrls[i]),str(imageIds[i])]
        myData.append(data)
        tempDATA.append(data)
    fname= 'checkpoints/checkpoint'+str(nStart)+'-'+str(per_page)+'.csv'
    tmpFile = open(fname, 'w')
    with tmpFile:
        writer = csv.writer(tmpFile)
        writer.writerows(tempDATA)




myFile = open('imdb_dataset_bn_movies.csv', 'w')
with myFile:
   writer = csv.writer(myFile)
   writer.writerows(myData)
