from data import distance_matrix, locations, coordinates
from optimizer import optimize_route
from map_visualization import create_map

def main():
    route = optimize_route(distance_matrix)

    print("\nOptimized Delivery Route:\n")

    for i in route:
        print(locations[i])

    create_map(route, coordinates, locations)

    print("\nMap saved as optimized_route.html")


if __name__ == "__main__":
    main()