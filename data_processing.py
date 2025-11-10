from data_loader import DataLoader
import os, sys

DATA_PATH = 'Cities.csv'

def main():
    if not os.path.exists(DATA_PATH):
        print('ERROR: Data file not found at', DATA_PATH)
        sys.exit(1)

    loader = DataLoader(DATA_PATH)
    tbl = loader.load_table()
    print('Loaded table with', len(tbl), 'rows. Normalized headers:', tbl.headers)

    def num(v):
        return v if isinstance(v, (int,float)) else None

    # 1. Find the maximum latitude
    max_lat = tbl.max('latitude') if 'latitude' in tbl.headers else None
    print('\n1) Maximum Latitude:', max_lat)

    # 2. Cities north of 50° latitude and west of 5° longitude
    north_west = tbl.where(lambda r: (num(r.get('latitude')) is not None and num(r.get('longitude')) is not None)
                          and r['latitude'] > 50 and r['longitude'] < 5) if ('latitude' in tbl.headers and 'longitude' in tbl.headers) else tbl.where(lambda r: False)
    print('\n2) Cities north of 50° and west of 5° (name, country, lat, lon):')
    for r in north_west.to_list():
        print(r.get('city'), r.get('country'), r.get('latitude'), r.get('longitude'))

    # 3. Show cities where temperature is below 10°C and country is not Sweden
    temp_field = 'temperature' if 'temperature' in tbl.headers else None
    low_temp = tbl.where(lambda r: (num(r.get(temp_field)) is not None) and r[temp_field] < 10 and r.get('country') != 'Sweden') if temp_field else tbl.where(lambda r: False)
    print('\n3) Cities with temp < 10°C and country != Sweden:')
    for r in low_temp.to_list():
        print(r.get('city'), r.get('country'), r.get(temp_field))

    # 4. What is the lowest temperature recorded in this table?
    min_temp = tbl.min(temp_field) if temp_field else None
    print('\n4) Lowest temperature:', min_temp)

    # 5. Retrieve cities with latitude >45 and temperature between 5 and 12
    mid_temp = tbl.where(lambda r: (num(r.get('latitude')) is not None and num(r.get(temp_field)) is not None)
                         and r['latitude'] > 45 and 5 <= r[temp_field] <= 12) if temp_field else tbl.where(lambda r: False)
    print('\n5) Cities with lat>45 and temp between 5 and 12:')
    for r in mid_temp.to_list():
        print(r.get('city'), r.get('country'), r.get('latitude'), r.get(temp_field))

    # 6. Find cities in France or Italy with latitude above 45°
    fr_it = tbl.where(lambda r: (num(r.get('latitude')) is not None) and r['latitude'] > 45 and (r.get('country') in ('France','Italy')))
    print('\n6) Cities in France or Italy with lat>45:')
    for r in fr_it.to_list():
        print(r.get('city'), r.get('country'), r.get('latitude'))

    # Save a short results summary to a file
    outp = os.path.join(os.path.dirname(DATA_PATH), 'oop_lab_2_results.txt')
    with open(outp, 'w', encoding='utf-8') as f:
        f.write('Loaded rows: ' + str(len(tbl)) + '\n')
        f.write('Max latitude: ' + str(max_lat) + '\n')
        f.write('Min temperature: ' + str(min_temp) + '\n')
        f.write('\n-- End of summary --\n')
    print('\nResults written to', outp)

if __name__ == '__main__':
    main()
