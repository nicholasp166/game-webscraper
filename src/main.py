from time import sleep
import requests
import json
import re
from playwright.sync_api import sync_playwright

class MHFetcher:
    def __init__(self, game:str) -> None:
        self.game = game
        self.base_url = f"https://monsterhunter{game}.wiki.fextralife.com/"


    def verifyUrl(self) ->bool:
        try:
            response = requests.get(self.base_url)
            return response.status_code == 200
        except requests.RequestException:
            return False

    def getArmorPiece(self, pieceName: str = "Armor") -> None:
        if self.verifyUrl():
            print(f"Fetching data for {pieceName} from {self.base_url}{pieceName}")
            with sync_playwright() as p:
                print("Opening page...")
                browser = p.chromium.launch(headless=True)
                page = browser.new_page()
                page.goto(f"{self.base_url}{pieceName}")
                
                # Find the table with the specified class
                print("Locating table...")
                table = page.locator('table.wiki_table.sortable.searchable').first
                
                # Get all rows from the table
                rows = table.locator('tr')

                # print header row
                header_cells = rows.nth(0).locator('td, th')
                header_count = header_cells.count()
                headers = [header_cells.nth(h).inner_text().strip() or f"col_{h}" for h in range(header_count)]
                print(' | '.join(headers))

                # collect rows and print each row as a simple ' | ' delimited line
                data_rows = []
                rows_count = rows.count()
                for i in range(1, rows_count):
                    row = rows.nth(i)
                    cells = row.locator('td, th')
                    cell_texts = []
                    for j in range(cells.count()):
                        cell = cells.nth(j)
                        text = cell.inner_text().strip()
                        imgs = cell.locator('img')
                        if not text and imgs.count() > 0:
                            img_texts = []
                            for k in range(imgs.count()):
                                img = imgs.nth(k)
                                img_texts.append(
                                    img.get_attribute('alt')
                                    or img.get_attribute('title')
                                    or (img.get_attribute('src') or img.get_attribute('data-src') or img.get_attribute('srcset') or '').split('/')[-1]
                                )
                            text = ', '.join([t for t in img_texts if t])
                        cell_texts.append(text)

                    # map header -> cell text
                    row_dict = {}
                    for idx, val in enumerate(cell_texts):
                        key = headers[idx] if idx < len(headers) else f"col_{idx}"
                        row_dict[key] = val
                    data_rows.append(row_dict)

                    #print(' | '.join(cell_texts))
                    #sleep(1)

                # write out to a sanitized filename based on pieceName
                safe_name = re.sub(r'[^A-Za-z0-9._-]', '_', pieceName)
                file_path = f"{safe_name}.json"
                with open(file_path, 'w', encoding='utf-8') as fh:
                    json.dump(data_rows, fh, ensure_ascii=False, indent=2)
                print(f"Wrote {len(data_rows)} rows to {file_path}")
                browser.close()

        else:
            print("Invalid URL or unable to reach the site.")
            
    def getWeapon(self, weaponName: str) -> None:
        if self.verifyUrl():
            print(f"Fetching data for {weaponName} from {self.base_url}{weaponName}")
            with sync_playwright() as p:
                print("Opening page...")
                browser = p.chromium.launch(headless=True)
                page = browser.new_page()
                page.goto(f"{self.base_url}{weaponName}")
                
                # Find the table with the specified class
                print("Locating table...")
                table = page.locator('table.wiki_table.sortable.searchable').first
                
                # Get all rows from the table
                rows = table.locator('tr')

                # print header row
                header_cells = rows.nth(0).locator('td, th')
                header_count = header_cells.count()
                headers = [header_cells.nth(h).inner_text().strip() or f"col_{h}" for h in range(header_count)]
                print(' | '.join(headers))

                # collect rows and print each row as a simple ' | ' delimited line
                data_rows = []
                rows_count = rows.count()
                for i in range(1, rows_count):
                    row = rows.nth(i)
                    cells = row.locator('td, th')
                    cell_texts = []
                    for j in range(cells.count()):
                        cell = cells.nth(j)
                        text = cell.inner_text().strip()
                        imgs = cell.locator('img')
                        if not text and imgs.count() > 0:
                            img_texts = []
                            for k in range(imgs.count()):
                                img = imgs.nth(k)
                                img_texts.append(
                                    img.get_attribute('alt')
                                    or img.get_attribute('title')
                                    or (img.get_attribute('src') or img.get_attribute('data-src') or img.get_attribute('srcset') or '').split('/')[-1]
                                )
                            text = ', '.join([t for t in img_texts if t])
                        cell_texts.append(text)

                    # map header -> cell text
                    row_dict = {}
                    for idx, val in enumerate(cell_texts):
                        key = headers[idx] if idx < len(headers) else f"col_{idx}"
                        row_dict[key] = val
                    data_rows.append(row_dict)

                    print(' | '.join(cell_texts))

                # write out to a sanitized filename based on weaponName
                safe_name = re.sub(r'[^A-Za-z0-9._-]', '_', weaponName)
                file_path = f"{safe_name}.json"
                with open(file_path, 'w', encoding='utf-8') as fh:
                    json.dump(data_rows, fh, ensure_ascii=False, indent=2)
                print(f"Wrote {len(data_rows)} rows to {file_path}")
                browser.close()
            
    def getTalismans(self) -> None:
        if self.verifyUrl():
            print(f"Fetching talismans data from {self.base_url}Talismans")
            with sync_playwright() as p:
                print("Opening page...")
                browser = p.chromium.launch(headless=True)
                page = browser.new_page()
                page.goto(f"{self.base_url}Talismans")
                
                # Find the table with the specified class
                print("Locating table...")
                table = page.locator('table.wiki_table.sortable.searchable').first
                
                # Get all rows from the table
                rows = table.locator('tr')

                # print header row
                header_cells = rows.nth(0).locator('td, th')
                header_count = header_cells.count()
                headers = [header_cells.nth(h).inner_text().strip() or f"col_{h}" for h in range(header_count)]
                print(' | '.join(headers))

                # collect rows and print each row as a simple ' | ' delimited line
                data_rows = []
                rows_count = rows.count()
                for i in range(1, rows_count):
                    row = rows.nth(i)
                    cells = row.locator('td, th')
                    cell_texts = []
                    for j in range(cells.count()):
                        cell = cells.nth(j)
                        text = cell.inner_text().strip()
                        imgs = cell.locator('img')
                        if not text and imgs.count() > 0:
                            img_texts = []
                            for k in range(imgs.count()):
                                img = imgs.nth(k)
                                img_texts.append(
                                    img.get_attribute('alt')
                                    or img.get_attribute('title')
                                    or (img.get_attribute('src') or img.get_attribute('data-src') or img.get_attribute('srcset') or '').split('/')[-1]
                                )
                            text = ', '.join([t for t in img_texts if t])
                        cell_texts.append(text)

                    # map header -> cell text
                    row_dict = {}
                    for idx, val in enumerate(cell_texts):
                        key = headers[idx] if idx < len(headers) else f"col_{idx}"
                        row_dict[key] = val
                    data_rows.append(row_dict)

                    print(' | '.join(cell_texts))

                # write out to a sanitized filename
               # file_path = "Talismans.json"
               # with open(file_path, 'w', encoding='utf-8') as fh:
               #     json.dump(data_rows, fh, ensure_ascii=False, indent=2)
               # print(f"Wrote {len(data_rows)} rows to {file_path}")
               # browser.close()
    

if __name__ == "__main__":
    fetcher = MHFetcher("wilds")
    #fetcher.getArmorPiece("Head+Armor")
    #fetcher.getArmorPiece("Chest+Armor")
    #fetcher.getArmorPiece("Arms+Armor")
    #fetcher.getArmorPiece("Waist+Armor")
    #fetcher.getArmorPiece("Legs+Armor")

    #fetcher.getWeapon("Great+Sword")
    #fetcher.getWeapon("Long+Sword")
    #fetcher.getWeapon("Sword+and+Shield")
    #fetcher.getWeapon("Dual+Blades")
    #fetcher.getWeapon("Hammer")
    #fetcher.getWeapon("Hunting+Horn")
    #fetcher.getWeapon("Lance")
    #fetcher.getWeapon("Gunlance")
    #fetcher.getWeapon("Switch+Axe")
    #fetcher.getWeapon("Charge+Blade")
    #fetcher.getWeapon("Insect+Glaive")
    #fetcher.getWeapon("Bow")
    #fetcher.getWeapon("Heavy+Bowgun")
    #fetcher.getWeapon("Light+Bowgun")
    
    #fetcher.getTalismans()
    
    print(fetcher.base_url)