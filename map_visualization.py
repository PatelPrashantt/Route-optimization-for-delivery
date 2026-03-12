import folium


def create_map(route, coordinates, locations):

    start_location = coordinates[0]

    m = folium.Map(location=start_location, zoom_start=13)

    route_coords = []

    for order, index in enumerate(route):

        lat, lon = coordinates[index]

        # Marker
        folium.Marker(
            location=(lat, lon),
            popup=locations[index],
            icon=folium.Icon(color="red")
        ).add_to(m)

        # Text label directly on map
        folium.map.Marker(
            [lat, lon],
            icon=folium.DivIcon(
                html=f"""<div style="font-size: 14px; color:black;">
                {order+1}. {locations[index]}
                </div>"""
            )
        ).add_to(m)

        route_coords.append((lat, lon))

    folium.PolyLine(route_coords, weight=5).add_to(m)

    m.save("optimized_route.html")
    