from bs4 import BeautifulSoup
import requests

class AutoDealScraper:
    base_url = 'https://www.autodeal.com.ph'  

    #get the brand names
    def get_brands(self, all_cars_url):  
        url = f"{self.base_url}"
        req_website = requests.get(all_cars_url).text
        web_soup = BeautifulSoup(req_website, 'html.parser')
        brandlink_list = []

        brand_links = web_soup.find_all('a', {'class' : 'darklink center pad5 ga_web_car_make_select'})
        for link in brand_links:
            brandlink = url + link.get('href')
            brandlink_list.append(brandlink)
        return brandlink_list #result of this function is the list of brand links

    #get the model name
    def get_models(self, brand_link):
        #save all links
        model_link_list = []
        for mlink in brand_link:
            model_req = requests.get(mlink).text
            model_soup = BeautifulSoup(model_req, 'html.parser')
            
            mlink = model_soup.findAll('a', {'class' : 'blocklink img-wrapper ga-tracker'})
            for l in mlink:
                constant_url = f'{self.base_url}'
                mlinks = constant_url + l.get('href')
                model_link_list.append(mlinks)
        return model_link_list
    
    #get the variant name
    def get_variant(self, model_link):
        car_names = []

        for varnames in model_link:
            str_bname = str(varnames).split('/')
            bname = str_bname[-2]
            mname = str_bname[-1]

            var_concat = varnames + '/variants'
            variant_req = requests.get(var_concat).text
            variant_soup = BeautifulSoup(variant_req, 'html.parser')

            #get the final href
            vlink = variant_soup.find_all('a', {'class' : 'bold h4 darklink ga-tracker'})
            for link in vlink:
                var_link = link.text
                #append the list of names
                car_names.append([bname, mname, var_link])
        return car_names