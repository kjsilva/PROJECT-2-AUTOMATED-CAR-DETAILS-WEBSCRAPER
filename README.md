# Automated Car Details Webscraper

This project is an automated webscraper designed to extract car details from online sources and save the results in a structured format. The project is organized into several directories for code, batch scripts, and results.

## Project Structure

```
README.md
BATCH/
		BATCH_FILE.bat
CODEBASE/
		autodealClass.ipynb
		autodealClass.py
		main_program.py
		samp.txt
		__pycache__/
RESULT/
		result.csv
```

## Features
- Automated scraping of car details from web sources
- Python scripts for scraping and data processing
- Batch file for automating script execution
- Results saved in CSV format for easy analysis

## Usage

1. **Install Requirements**
	 - Ensure you have Python 3.x installed.
	 - Install required packages (if any) as specified in the code files.

2. **Run the Scraper**
	 - You can run the main program directly:
		 ```bash
		 python CODEBASE/main_program.py
		 ```
	 - Or use the batch file for automation:
		 ```cmd
		 BATCH/BATCH_FILE.bat
		 ```

3. **View Results**
	 - Scraped data will be saved in `RESULT/result.csv`.

## Files Overview
- `CODEBASE/autodealClass.py`: Main scraping logic and classes.
- `CODEBASE/main_program.py`: Entry point for running the scraper.
- `CODEBASE/autodealClass.ipynb`: Jupyter notebook for development and testing.
- `BATCH/BATCH_FILE.bat`: Batch script to automate running the scraper.
- `RESULT/result.csv`: Output file containing scraped car details.

## Notes
- Make sure to comply with the terms of service of the websites you scrape.
- For large-scale scraping, consider adding delays or using proxies to avoid being blocked.

## License
This project is for educational purposes. Please check the code comments for any additional licensing information.
# PROJECT-2-AUTOMATED-CAR-DETAILS-WEBSCRAPER
WEBSCRAPER USING PYTHON BEAUTIFULSOUP 
