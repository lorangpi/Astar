# imports and setup
import math
import pandas as pd

locations_df = None
distances_df = None

def load_data(file):
    '''Fetch the data into panda dataframes from an input file name.
       
       Args
       ----
       file: str - file name
       
       Returns
       -------
       locations_df: pd.dataframe - the latitute/longitude of each city
       distances_df: pd.dataframe - the distances between each reachable pair of cities
    '''
    # Reads input file
    locations = list()
    distances = list()
    quee = ['distance', 'location']
    file_head = None
    for line in open(file):
        li=line.strip()
        if li.startswith("#"):
            file_head = quee.pop()
        elif file_head == 'location':
            line_list = line.rstrip().split(" ")
            city = ' '.join(line_list[:-2])
            line_list = [city, math.radians(float(line_list[-2])), math.radians(float(line_list[-1]))]
            locations.append(line_list)
        elif file_head == 'distance':
            line_list = line.rstrip().replace(":",",").split(", ")
            line_list[2] = float(line_list[2])
            line_list_reverse = [line_list[1], line_list[0], line_list[2]]
            distances.append(line_list)
            distances.append(line_list_reverse)

    global locations_df
    global distances_df
    locations_df = pd.DataFrame(locations, columns=['city','latitude','longitude'])
    distances_df = pd.DataFrame(distances, columns=['city1','city2','distance'])
    return locations_df, distances_df


def get_possible_destinations(city):
    '''Generates lists of possible destinations from the input city.
       
       Args
       ----
       city: str - departure city name
       distances_df: pd.dataframe - the distances between each reachable pair of cities
       
       Returns
       -------
       next_city_list: list of destinations reachable from the departure city
       distance_list: their respective distance from the departure city
    '''
    
    destinations_df = distances_df.loc[distances_df['city1'] == city]
    
    
    return destinations_df['city2'].tolist(), destinations_df['distance'].tolist()

def get_Haversine_distance(city1, city2):
    '''Computes the distance, using the Haversine formula, from city1 to city2.
       
       Args
       ----
       city1: str - departure city name
       city2: str - arrival city name
       locations_df: pd.dataframe - the latitute/longitude of each city
       
       Returns
       -------
       d: float - distance, using the Haversine formula, from city1 to city2
    '''


    city1_df = locations_df.loc[locations_df['city'] == city1]
    city2_df = locations_df.loc[locations_df['city'] == city2]
    R = 3961 #miles

    lon1 = city1_df["longitude"].values[0]
    lat1 = city1_df["latitude"].values[0]
    lon2 = city2_df["longitude"].values[0]
    lat2 = city2_df["latitude"].values[0]

    dlon = lon2 - lon1
    dlat = lat2 - lat1
    
    a = (math.sin(dlat/2))**2 + math.cos(lat1) * math.cos(lat2) * (math.sin(dlon/2))**2
    c = 2 * math.atan2( math.sqrt(a), math.sqrt(1-a) )
    d = R * c
    
    return d

def printSolution(solution_node):
    '''Prints out solution path from start-to-finish, after best-first-search.
       Back-tracks from solution to start and prints the states of 
       a solution path, in (start -> solution) order.
       
       Args
       ----
       solution_node: a TreeNode returned by best_first_search()
    ''' 
    solution_path = [solution_node]
    parent = solution_node.parent
    while parent != None:
        solution_path.insert(0, parent)
        parent = parent.parent

    print("Route found: ", ' -> '.join([str(solution_path[i]) for i in range(0, len(solution_path))]))