from autodealClass import AutoDealScraper
import pandas as pd

def main():
    #create an instance
    scraper = AutoDealScraper()
    autodeal_url = 'https://www.autodeal.com.ph/cars'
    try:
        #get brand links
        blink = scraper.get_brands(autodeal_url)
        #get model links
        mlink = scraper.get_models(blink)
        #get variant links
        name_df = scraper.get_variant(mlink)

        #convert the list to dataframe
        df = pd.DataFrame(name_df, columns=(['BRAND NAME', 'MODEL NAME', 'VARIANTS NAME']))
        #save the csv file to local folder
        df.to_csv(r'D:\downloads\KJCS_SAMP_CAR_AUTOMATED_WS\RESULT\result.csv', sep = '|', index = False)
    except:
        pass
main()