import streamlit as st
import pandas as pd
import numpy as np
from collections import deque
import json
import os
from datetime import datetime

# Set page configuration
st.set_page_config(
    page_title="Train Management System",
    page_icon="🚂",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'trains' not in st.session_state:
    st.session_state.trains = []
    
if 'passengers' not in st.session_state:
    st.session_state.passengers = []
    
if 'routes' not in st.session_state:
    st.session_state.routes = {}
    
if 'cancellation_history' not in st.session_state:
    st.session_state.cancellation_history = []
    
if 'stations' not in st.session_state:
    st.session_state.stations = ["New Delhi", "Jaipur", "Ahmedabad", "Mumbai", "Chennai", "Kolkata"]

# Data persistence functions
def save_data():
    """Save all data to JSON files"""
    try:
        # Save trains
        trains_data = []
        for train in st.session_state.trains:
            train_dict = {
                'train_id': train.train_id,
                'train_name': train.train_name,
                'source': train.source,
                'destination': train.destination,
                'total_seats': train.total_seats,
                'available_seats': train.available_seats,
                'confirmed_passengers': [],
                'waiting_list': []
            }
            
            # Save confirmed passengers
            for passenger in train.confirmed_passengers:
                train_dict['confirmed_passengers'].append({
                    'passenger_id': passenger.passenger_id,
                    'name': passenger.name,
                    'age': passenger.age,
                    'gender': passenger.gender,
                    'seat_number': passenger.seat_number,
                    'status': passenger.status,
                    'booking_time': passenger.booking_time
                })
            
            # Save waiting list
            for passenger in train.waiting_list:
                train_dict['waiting_list'].append({
                    'passenger_id': passenger.passenger_id,
                    'name': passenger.name,
                    'age': passenger.age,
                    'gender': passenger.gender,
                    'status': passenger.status,
                    'booking_time': passenger.booking_time
                })
            
            trains_data.append(train_dict)
        
        # Save passengers
        passengers_data = []
        for passenger in st.session_state.passengers:
            passengers_data.append({
                'passenger_id': passenger.passenger_id,
                'name': passenger.name,
                'age': passenger.age,
                'gender': passenger.gender,
                'train_id': passenger.train_id,
                'seat_number': passenger.seat_number,
                'status': passenger.status,
                'booking_time': passenger.booking_time
            })
        
        # Save all data
        data = {
            'trains': trains_data,
            'passengers': passengers_data,
            'routes': st.session_state.routes,
            'cancellation_history': st.session_state.cancellation_history,
            'stations': st.session_state.stations,
            'last_saved': datetime.now().isoformat()
        }
        
        with open('train_data.json', 'w') as f:
            json.dump(data, f, indent=2)
        
        return True
    except Exception as e:
        st.error(f"Error saving data: {str(e)}")
        return False

def load_data():
    """Load data from JSON files"""
    try:
        if os.path.exists('train_data.json'):
            with open('train_data.json', 'r') as f:
                data = json.load(f)
            
            # Load trains
            st.session_state.trains = []
            for train_data in data.get('trains', []):
                train = Train(
                    train_data['train_id'],
                    train_data['train_name'],
                    train_data['source'],
                    train_data['destination'],
                    train_data['total_seats']
                )
                train.available_seats = train_data['available_seats']
                
                # Load confirmed passengers
                for passenger_data in train_data.get('confirmed_passengers', []):
                    passenger = Passenger(
                        passenger_data['passenger_id'],
                        passenger_data['name'],
                        passenger_data['age'],
                        passenger_data['gender'],
                        train.train_id
                    )
                    passenger.seat_number = passenger_data['seat_number']
                    passenger.status = passenger_data['status']
                    passenger.booking_time = passenger_data['booking_time']
                    train.confirmed_passengers.append(passenger)
                
                # Load waiting list
                for passenger_data in train_data.get('waiting_list', []):
                    passenger = Passenger(
                        passenger_data['passenger_id'],
                        passenger_data['name'],
                        passenger_data['age'],
                        passenger_data['gender'],
                        train.train_id
                    )
                    passenger.status = passenger_data['status']
                    passenger.booking_time = passenger_data['booking_time']
                    train.waiting_list.append(passenger)
                
                st.session_state.trains.append(train)
            
            # Load passengers by reference from loaded trains
            st.session_state.passengers = []
            for train in st.session_state.trains:
                st.session_state.passengers.extend(train.confirmed_passengers)
                st.session_state.passengers.extend(train.waiting_list)
            
            # Load other data
            st.session_state.routes = data.get('routes', {})
            st.session_state.cancellation_history = data.get('cancellation_history', [])
            st.session_state.stations = data.get('stations', [])
            
            st.success(f"Data loaded successfully! (Last saved: {data.get('last_saved', 'Unknown')})")
            return True
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        return False

# Auto-save data periodically
def auto_save():
    if st.session_state.get('auto_save_enabled', True):
        save_data()

# Data structures simulation
class Passenger:
    def __init__(self, passenger_id, name, age, gender, train_id):
        self.passenger_id = passenger_id
        self.name = name
        self.age = age
        self.gender = gender
        self.train_id = train_id
        self.seat_number = None
        self.status = "Waiting"
        self.booking_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

class Train:
    def __init__(self, train_id, train_name, source, destination, total_seats):
        self.train_id = train_id
        self.train_name = train_name
        self.source = source
        self.destination = destination
        self.total_seats = total_seats
        self.available_seats = total_seats
        self.confirmed_passengers = []  # Linked list simulation
        self.waiting_list = deque()     # Queue for waiting passengers

class RouteGraph:
    def __init__(self):
        self.adj_list = {}
    
    def add_station(self, station):
        if station not in self.adj_list:
            self.adj_list[station] = []
    
    def add_route(self, source, destination, distance):
        if source not in self.adj_list:
            self.adj_list[source] = []
        if destination not in self.adj_list:
            self.adj_list[destination] = []
        
        self.adj_list[source].append((destination, distance))
        self.adj_list[destination].append((source, distance))  # Bidirectional
    
    def bfs_shortest_path(self, start, end):
        if start not in self.adj_list or end not in self.adj_list:
            return None, 0
        
        visited = {start: (None, 0)}
        queue = deque([start])
        
        while queue:
            current = queue.popleft()
            
            if current == end:
                # Reconstruct path
                path = []
                total_distance = visited[current][1]
                while current is not None:
                    path.append(current)
                    current = visited[current][0]
                return path[::-1], total_distance
            
            for neighbor, distance in self.adj_list[current]:
                if neighbor not in visited:
                    visited[neighbor] = (current, visited[current][1] + distance)
                    queue.append(neighbor)
        
        return None, 0

# Initialize route graph
if 'route_graph' not in st.session_state:
    st.session_state.route_graph = RouteGraph()
    # Add sample stations and routes
    for station in st.session_state.stations:
        st.session_state.route_graph.add_station(station)
    
    # Add sample routes
    st.session_state.route_graph.add_route("New Delhi", "Jaipur", 250)
    st.session_state.route_graph.add_route("New Delhi", "Ahmedabad", 800)
    st.session_state.route_graph.add_route("Ahmedabad", "Mumbai", 500)
    st.session_state.route_graph.add_route("New Delhi", "Kolkata", 1400)
    st.session_state.route_graph.add_route("New Delhi", "Chennai", 2100)
    st.session_state.route_graph.add_route("Mumbai", "Chennai", 1300)

# Utility functions
def find_train_by_id(train_id):
    for train in st.session_state.trains:
        if train.train_id == train_id:
            return train
    return None

def find_passenger_by_id(passenger_id):
    for passenger in st.session_state.passengers:
        if passenger.passenger_id == passenger_id:
            return passenger
    return None

def get_next_seat_number(train):
    return train.total_seats - train.available_seats + 1

def move_from_waiting_to_confirmed(train):
    """Move passenger from waiting list to confirmed when seat becomes available"""
    if train.waiting_list and train.available_seats > 0:
        waiting_passenger = train.waiting_list.popleft()
        waiting_passenger.status = "Confirmed"
        waiting_passenger.seat_number = get_next_seat_number(train)
        train.confirmed_passengers.append(waiting_passenger)
        train.available_seats -= 1
        return waiting_passenger
    return None

# Dashboard
def show_dashboard():
    st.subheader("Dashboard Overview")
    
    total_trains = len(st.session_state.trains)
    total_passengers = len(st.session_state.passengers)
    total_confirmed = sum(len(train.confirmed_passengers) for train in st.session_state.trains)
    total_waiting = sum(len(train.waiting_list) for train in st.session_state.trains)
    
    # Custom HTML metrics grid using the CSS stylesheet
    st.markdown(f"""
    <div class="kpi-container">
        <div class="kpi-card card-gradient-trains">
            <h3>Total Trains</h3>
            <p>{total_trains}</p>
            <div class="kpi-icon">🚄</div>
        </div>
        <div class="kpi-card card-gradient-passengers">
            <h3>Total Passengers</h3>
            <p>{total_passengers}</p>
            <div class="kpi-icon">👥</div>
        </div>
        <div class="kpi-card card-gradient-confirmed">
            <h3>Confirmed Tickets</h3>
            <p>{total_confirmed}</p>
            <div class="kpi-icon">🎟️</div>
        </div>
        <div class="kpi-card card-gradient-waiting">
            <h3>Waiting List</h3>
            <p>{total_waiting}</p>
            <div class="kpi-icon">⏳</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Quick stats
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Recent Trains")
        if st.session_state.trains:
            train_data = []
            for train in st.session_state.trains[-5:]:  # Last 5 trains
                train_data.append({
                    "ID": train.train_id,
                    "Name": train.train_name,
                    "Route": f"{train.source} → {train.destination}",
                    "Seats": f"{train.available_seats}/{train.total_seats}"
                })
            st.dataframe(pd.DataFrame(train_data), use_container_width=True)
        else:
            st.info("No trains added yet. Go to Train Management to add trains.")
    
    with col2:
        st.subheader("Recent Bookings")
        if st.session_state.passengers:
            recent_passengers = st.session_state.passengers[-5:]  # Last 5 passengers
            passenger_data = []
            for passenger in recent_passengers:
                train = find_train_by_id(passenger.train_id)
                passenger_data.append({
                    "Name": passenger.name,
                    "Train": train.train_name if train else "Unknown",
                    "Status": passenger.status,
                    "Seat": passenger.seat_number if passenger.seat_number else "N/A"
                })
            st.dataframe(pd.DataFrame(passenger_data), use_container_width=True)
        else:
            st.info("No passengers booked yet. Go to Passenger Management to book tickets.")

def show_passenger_management():
    st.header("🎫 Passenger Management")
    
    tab1, tab2, tab3 = st.tabs(["Book Ticket", "Cancel Ticket", "View Passengers"])
    
    # Book Ticket
    with tab1:
        st.subheader("Book Ticket")
        if not st.session_state.trains:
            st.info("No trains available. Please add trains first.")
            return
        
        with st.form("book_ticket_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                train_id = st.selectbox(
                    "Select Train:",
                    [train.train_id for train in st.session_state.trains],
                    format_func=lambda x: f"Train {x}: {next(t.train_name for t in st.session_state.trains if t.train_id == x)}"
                )
                passenger_id = st.number_input("Passenger ID", min_value=1, step=1)
                name = st.text_input("Passenger Name")
            
            with col2:
                age = st.number_input("Age", min_value=1, max_value=120, step=1)
                gender = st.selectbox("Gender", ["Male", "Female", "Other"])
            
            submitted = st.form_submit_button("Book Ticket")
            
            if submitted:
                if passenger_id and name and age and gender:
                    # Check if passenger ID already exists
                    if find_passenger_by_id(passenger_id):
                        st.error(f"Passenger with ID {passenger_id} already exists!")
                    else:
                        train = find_train_by_id(train_id)
                        if train:
                            new_passenger = Passenger(passenger_id, name, age, gender[0], train_id)
                            st.session_state.passengers.append(new_passenger)
                            
                            if train.available_seats > 0:
                                # Confirm booking
                                new_passenger.status = "Confirmed"
                                new_passenger.seat_number = get_next_seat_number(train)
                                train.confirmed_passengers.append(new_passenger)
                                train.available_seats -= 1
                                st.success(f"Ticket booked successfully! Seat Number: {new_passenger.seat_number}")
                                st.info(f"Status: {new_passenger.status}")
                            else:
                                # Add to waiting list
                                train.waiting_list.append(new_passenger)
                                st.warning("No seats available. Added to waiting list.")
                                st.info(f"Position in waiting list: {len(train.waiting_list)}")
                        else:
                            st.error("Selected train not found!")
                else:
                    st.error("Please fill all fields!")
    
    # Cancel Ticket
    with tab2:
        st.subheader("Cancel Ticket")
        if not st.session_state.passengers:
            st.info("No passengers found.")
            return
        
        # Show only confirmed passengers for cancellation
        confirmed_passengers = [p for p in st.session_state.passengers if p.status == "Confirmed"]
        if not confirmed_passengers:
            st.info("No confirmed passengers to cancel.")
            return
        
        cancel_passenger_id = st.selectbox(
            "Select passenger to cancel:",
            [p.passenger_id for p in confirmed_passengers],
            format_func=lambda x: f"ID {x}: {next(p.name for p in confirmed_passengers if p.passenger_id == x)}"
        )
        
        if st.button("Cancel Ticket"):
            passenger_to_cancel = find_passenger_by_id(cancel_passenger_id)
            if passenger_to_cancel:
                train = find_train_by_id(passenger_to_cancel.train_id)
                if train:
                    # Remove from confirmed passengers safely
                    if passenger_to_cancel in train.confirmed_passengers:
                        train.confirmed_passengers.remove(passenger_to_cancel)
                    else:
                        # Fallback matching by ID if object reference differs
                        for p in train.confirmed_passengers:
                            if p.passenger_id == passenger_to_cancel.passenger_id:
                                train.confirmed_passengers.remove(p)
                                break
                    train.available_seats += 1
                    
                    # Add to cancellation history
                    cancellation_record = {
                        "passenger_id": passenger_to_cancel.passenger_id,
                        "passenger_name": passenger_to_cancel.name,
                        "train_id": passenger_to_cancel.train_id,
                        "train_name": train.train_name,
                        "seat_number": passenger_to_cancel.seat_number,
                        "cancellation_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    }
                    st.session_state.cancellation_history.append(cancellation_record)
                    
                    # Remove from passengers list
                    st.session_state.passengers.remove(passenger_to_cancel)
                    
                    # Move someone from waiting list to confirmed
                    moved_passenger = move_from_waiting_to_confirmed(train)
                    
                    st.success(f"Ticket for {passenger_to_cancel.name} cancelled successfully!")
                    if moved_passenger:
                        st.info(f"Passenger {moved_passenger.name} moved from waiting list to seat {moved_passenger.seat_number}")
                else:
                    st.error("Train not found!")
            else:
                st.error("Passenger not found!")
    
    # View Passengers
    with tab3:
        st.subheader("All Passengers")
        if st.session_state.passengers:
            passenger_data = []
            for passenger in st.session_state.passengers:
                train = find_train_by_id(passenger.train_id)
                passenger_data.append({
                    "Passenger ID": passenger.passenger_id,
                    "Name": passenger.name,
                    "Age": passenger.age,
                    "Gender": passenger.gender,
                    "Train": train.train_name if train else "Unknown",
                    "Status": passenger.status,
                    "Seat Number": str(passenger.seat_number) if passenger.seat_number else "N/A",
                    "Booking Time": passenger.booking_time
                })
            
            df = pd.DataFrame(passenger_data)
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No passengers found.")


def show_route_management():
    st.header("🗺️ Route Management")
    
    tab1, tab2, tab3, tab4 = st.tabs(["Add Station", "Add Route", "Find Shortest Route", "View All Routes"])
    
    # Add Station
    with tab1:
        st.subheader("Add New Station")
        with st.form("add_station_form"):
            station_name = st.text_input("Station Name")
            submitted = st.form_submit_button("Add Station")
            
            if submitted:
                if station_name:
                    if station_name not in st.session_state.stations:
                        st.session_state.stations.append(station_name)
                        st.session_state.route_graph.add_station(station_name)
                        st.success(f"Station '{station_name}' added successfully!")
                    else:
                        st.warning(f"Station '{station_name}' already exists!")
                else:
                    st.error("Please enter a station name!")
    
    # Add Route
    with tab2:
        st.subheader("Add New Route")
        if len(st.session_state.stations) < 2:
            st.info("Add at least 2 stations to create routes.")
            return
        
        with st.form("add_route_form"):
            col1, col2, col3 = st.columns(3)
            
            with col1:
                source = st.selectbox("Source Station", st.session_state.stations)
            
            with col2:
                destination = st.selectbox("Destination Station", st.session_state.stations)
            
            with col3:
                distance = st.number_input("Distance (km)", min_value=1, step=1)
            
            submitted = st.form_submit_button("Add Route")
            
            if submitted:
                if source and destination and distance:
                    if source == destination:
                        st.error("Source and destination cannot be the same!")
                    else:
                        st.session_state.route_graph.add_route(source, destination, distance)
                        st.success(f"Route added from '{source}' to '{destination}' ({distance} km)!")
                else:
                    st.error("Please fill all fields!")
    
    # Find Shortest Route
    with tab3:
        st.subheader("Find Shortest Route")
        if len(st.session_state.stations) < 2:
            st.info("Add at least 2 stations to find routes.")
            return
        
        col1, col2 = st.columns(2)
        
        with col1:
            start_station = st.selectbox("Starting Station", st.session_state.stations)
        
        with col2:
            end_station = st.selectbox("Destination Station", st.session_state.stations)
        
        if st.button("Find Shortest Route"):
            if start_station and end_station:
                if start_station == end_station:
                    st.error("Start and end stations cannot be the same!")
                else:
                    path, total_distance = st.session_state.route_graph.bfs_shortest_path(start_station, end_station)
                    
                    if path:
                        st.success("Shortest route found!")
                        st.write(f"**Total Distance:** {total_distance} km")
                        
                        # Display route
                        route_text = " → ".join(path)
                        st.write(f"**Route:** {route_text}")
                        
                        # Visual representation
                        st.write("**Route Visualization:**")
                        for i, station in enumerate(path):
                            if i == 0:
                                st.write(f"📍 Start: {station}")
                            elif i == len(path) - 1:
                                st.write(f"🏁 End: {station}")
                            else:
                                st.write(f"→ {station}")
                    else:
                        st.error(f"No route found between '{start_station}' and '{end_station}'!")
            else:
                st.error("Please select both start and end stations!")
    
    # View All Routes
    with tab4:
        st.subheader("All Routes")
        if st.session_state.route_graph.adj_list:
            route_data = []
            for station, connections in st.session_state.route_graph.adj_list.items():
                if connections:
                    for connected_station, distance in connections:
                        # Avoid duplicate routes (since graph is bidirectional)
                        if station < connected_station:
                            route_data.append({
                                "From": station,
                                "To": connected_station,
                                "Distance (km)": distance
                            })
            
            if route_data:
                df = pd.DataFrame(route_data)
                st.dataframe(df, use_container_width=True)
            else:
                st.info("No routes available.")
        else:
            st.info("No routes available. Add stations and routes first.")


def show_reports():
    st.title("📊 Reports & Analytics")
    st.markdown("---")
    
    tab1, tab2, tab3 = st.tabs(["Cancellation History", "Train Utilization", "System Statistics"])
    
    # Cancellation History
    with tab1:
        st.subheader("Cancellation History")
        if st.session_state.cancellation_history:
            df = pd.DataFrame(st.session_state.cancellation_history)
            st.dataframe(df, use_container_width=True)
            
            # Statistics
            st.markdown("---")
            col1, col2 = st.columns(2)
            
            with col1:
                st.metric("Total Cancellations", len(st.session_state.cancellation_history))
            
            with col2:
                trains_cancelled = len(set(record["train_id"] for record in st.session_state.cancellation_history))
                st.metric("Trains Affected", trains_cancelled)
        else:
            st.info("No cancellation history available.")
    
    # Train Utilization
    with tab2:
        st.subheader("Train Utilization Report")
        if st.session_state.trains:
            utilization_data = []
            for train in st.session_state.trains:
                total_booked = len(train.confirmed_passengers) + len(train.waiting_list)
                utilization_rate = (total_booked / train.total_seats * 100) if train.total_seats > 0 else 0
                
                utilization_data.append({
                    "Train ID": train.train_id,
                    "Train Name": train.train_name,
                    "Total Seats": train.total_seats,
                    "Confirmed": len(train.confirmed_passengers),
                    "Waiting": len(train.waiting_list),
                    "Available": train.available_seats,
                    "Utilization %": round(utilization_rate, 2)
                })
            
            df = pd.DataFrame(utilization_data)
            st.dataframe(df, use_container_width=True)
            
            # Occupancy Progress Bars
            st.markdown("---")
            st.write("**Visual Occupancy Levels:**")
            for train in st.session_state.trains:
                total_booked = len(train.confirmed_passengers) + len(train.waiting_list)
                utilization_rate = (total_booked / train.total_seats) if train.total_seats > 0 else 0
                
                c1, c2 = st.columns([1, 2])
                with c1:
                    st.write(f"**{train.train_name}** ({train.train_id})")
                    st.caption(f"{total_booked} of {train.total_seats} seats occupied ({round(utilization_rate*100, 1)}%)")
                with c2:
                    st.progress(min(utilization_rate, 1.0))
            
            # Chart
            st.markdown("---")
            st.write("**Utilization Chart:**")
            chart_data = df.set_index("Train Name")[["Confirmed", "Waiting", "Available"]]
            st.bar_chart(chart_data)
        else:
            st.info("No trains available for utilization report.")
    
    # System Statistics
    with tab3:
        st.subheader("System Statistics")
        
        # Grid of stats using custom KPI cards (similar to Dashboard)
        total_trains = len(st.session_state.trains)
        total_passengers = len(st.session_state.passengers)
        total_confirmed = sum(len(train.confirmed_passengers) for train in st.session_state.trains)
        total_waiting = sum(len(train.waiting_list) for train in st.session_state.trains)
        
        st.markdown(f"""
        <div class="kpi-container">
            <div class="kpi-card card-gradient-trains">
                <h3>Total Trains</h3>
                <p>{total_trains}</p>
                <div class="kpi-icon">🚄</div>
            </div>
            <div class="kpi-card card-gradient-passengers">
                <h3>Total Passengers</h3>
                <p>{total_passengers}</p>
                <div class="kpi-icon">👥</div>
            </div>
            <div class="kpi-card card-gradient-confirmed">
                <h3>Confirmed</h3>
                <p>{total_confirmed}</p>
                <div class="kpi-icon">🎟️</div>
            </div>
            <div class="kpi-card card-gradient-waiting">
                <h3>Waiting</h3>
                <p>{total_waiting}</p>
                <div class="kpi-icon">⏳</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Additional statistics
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Train Distribution:**")
            if st.session_state.trains:
                source_counts = {}
                dest_counts = {}
                
                for train in st.session_state.trains:
                    source_counts[train.source] = source_counts.get(train.source, 0) + 1
                    dest_counts[train.destination] = dest_counts.get(train.destination, 0) + 1
                
                st.write("By Source Stations:")
                for station, count in source_counts.items():
                    st.write(f"- {station}: {count} trains")
                
                st.write("By Destination Stations:")
                for station, count in dest_counts.items():
                    st.write(f"- {station}: {count} trains")
            else:
                st.info("No trains available.")
        
        with col2:
            st.write("**Passenger Statistics:**")
            if st.session_state.passengers:
                male_count = len([p for p in st.session_state.passengers if p.gender == "M"])
                female_count = len([p for p in st.session_state.passengers if p.gender == "F"])
                other_count = len([p for p in st.session_state.passengers if p.gender == "O"])
                
                st.write(f"Male: {male_count}")
                st.write(f"Female: {female_count}")
                st.write(f"Other: {other_count}")
                
                # Age distribution
                ages = [p.age for p in st.session_state.passengers]
                if ages:
                    st.write(f"Average Age: {sum(ages)/len(ages):.1f} years")
                    st.write(f"Age Range: {min(ages)} - {max(ages)} years")
            else:
                st.info("No passengers available.")
                
        # Interactive Typewriter Terminal Console
        st.markdown("---")
        st.write("**💻 Live System Console Logs:**")
        st.markdown("""
        <div class="terminal-window">
            <div class="terminal-header">
                <span class="terminal-dot dot-red"></span>
                <span class="terminal-dot dot-yellow"></span>
                <span class="terminal-dot dot-green"></span>
                <span class="terminal-title">train_system_console.sh</span>
            </div>
            <div class="terminal-body">
                <div class="terminal-line line-1">> Connecting to Train Routing System Graph... Active! (6 Stations, 6 Routes Loaded)</div>
                <div class="terminal-line line-2">> Computing shortest paths using Breadth-First Search (BFS)... Done.</div>
                <div class="terminal-line line-3">> Loading Passenger Booking Queue & Stack Cancellation History... Success.</div>
                <div class="terminal-line line-4">> System ready. Standing by for new bookings and operations...</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

def show_train_management():
    st.header("🚄 Train Management")
    
    tab1, tab2, tab3, tab4 = st.tabs(["Add Train", "View All Trains", "Search Train", "Delete Train"])
    
    # Add Train
    with tab1:
        st.subheader("Add New Train")
        with st.form("add_train_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                train_id = st.number_input("Train ID", min_value=1, step=1)
                train_name = st.text_input("Train Name")
                source = st.selectbox("Source Station", st.session_state.stations)
            
            with col2:
                destination = st.selectbox("Destination Station", st.session_state.stations)
                total_seats = st.number_input("Total Seats", min_value=1, max_value=1000, step=1)
            
            submitted = st.form_submit_button("Add Train")
            
            if submitted:
                if train_id and train_name and source and destination and total_seats:
                    # Check if train ID already exists
                    if find_train_by_id(train_id):
                        st.error(f"Train with ID {train_id} already exists!")
                    else:
                        new_train = Train(train_id, train_name, source, destination, total_seats)
                        st.session_state.trains.append(new_train)
                        st.success(f"Train '{train_name}' added successfully!")
                else:
                    st.error("Please fill all fields!")
    
    # View All Trains
    with tab2:
        st.subheader("All Trains")
        if st.session_state.trains:
            train_data = []
            for train in st.session_state.trains:
                train_data.append({
                    "Train ID": train.train_id,
                    "Train Name": train.train_name,
                    "Source": train.source,
                    "Destination": train.destination,
                    "Total Seats": train.total_seats,
                    "Available Seats": train.available_seats,
                    "Confirmed": len(train.confirmed_passengers),
                    "Waiting": len(train.waiting_list)
                })
            
            df = pd.DataFrame(train_data)
            st.dataframe(df, use_container_width=True)
            
            # Show detailed passenger list for selected train
            st.markdown("---")
            selected_train_id = st.selectbox(
                "View passengers for train:", 
                [train.train_id for train in st.session_state.trains],
                format_func=lambda x: f"Train {x}: {next(t.train_name for t in st.session_state.trains if t.train_id == x)}"
            )
            
            selected_train = find_train_by_id(selected_train_id)
            if selected_train:
                st.write(f"**Train: {selected_train.train_name}**")
                
                # Confirmed passengers
                if selected_train.confirmed_passengers:
                    st.write("**Confirmed Passengers:**")
                    confirmed_data = []
                    for passenger in selected_train.confirmed_passengers:
                        confirmed_data.append({
                            "Passenger ID": passenger.passenger_id,
                            "Name": passenger.name,
                            "Age": passenger.age,
                            "Gender": passenger.gender,
                            "Seat Number": passenger.seat_number
                        })
                    st.dataframe(pd.DataFrame(confirmed_data), use_container_width=True)
                else:
                    st.info("No confirmed passengers for this train.")
                
                # Waiting list
                if selected_train.waiting_list:
                    st.write("**Waiting List:**")
                    waiting_data = []
                    for i, passenger in enumerate(selected_train.waiting_list, 1):
                        waiting_data.append({
                            "Position": i,
                            "Passenger ID": passenger.passenger_id,
                            "Name": passenger.name,
                            "Age": passenger.age,
                            "Gender": passenger.gender
                        })
                    st.dataframe(pd.DataFrame(waiting_data), use_container_width=True)
                else:
                    st.info("No passengers in waiting list for this train.")
        else:
            st.info("No trains available. Add trains using the 'Add Train' tab.")
    
    # Search Train
    with tab3:
        st.subheader("Search Train")
        search_id = st.number_input("Enter Train ID to search:", min_value=1, step=1)
        
        if st.button("Search"):
            train = find_train_by_id(search_id)
            if train:
                st.success(f"Train found!")
                st.write(f"**Train ID:** {train.train_id}")
                st.write(f"**Train Name:** {train.train_name}")
                st.write(f"**Route:** {train.source} → {train.destination}")
                st.write(f"**Total Seats:** {train.total_seats}")
                st.write(f"**Available Seats:** {train.available_seats}")
                st.write(f"**Confirmed Passengers:** {len(train.confirmed_passengers)}")
                st.write(f"**Waiting List:** {len(train.waiting_list)}")
            else:
                st.error(f"Train with ID {search_id} not found!")
    
    # Delete Train
    with tab4:
        st.subheader("Delete Train")
        if st.session_state.trains:
            delete_id = st.selectbox(
                "Select train to delete:",
                [train.train_id for train in st.session_state.trains],
                format_func=lambda x: f"Train {x}: {next(t.train_name for t in st.session_state.trains if t.train_id == x)}"
            )
            
            if st.button("Delete Train"):
                train_to_delete = find_train_by_id(delete_id)
                if train_to_delete:
                    # Remove passengers associated with this train
                    st.session_state.passengers = [
                        p for p in st.session_state.passengers 
                        if p.train_id != delete_id
                    ]
                    
                    # Remove the train
                    st.session_state.trains.remove(train_to_delete)
                    st.success(f"Train '{train_to_delete.train_name}' deleted successfully!")
                else:
                    st.error("Train not found!")
        else:
            st.info("No trains available to delete.")

# Main app
def main():
    # Load custom CSS stylesheet
    if os.path.exists("index.css"):
        with open("index.css", "r") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
            
    # Auto-load database on initial load
    if 'data_loaded_on_start' not in st.session_state:
        st.session_state.data_loaded_on_start = True
        load_data()
            
    st.title("🚂 Train Management System")
    st.markdown("---")
    
    # Data persistence controls
    with st.sidebar.expander("💾 Data Management", expanded=False):
        st.subheader("Data Persistence")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("💾 Save Data"):
                if save_data():
                    st.success("Data saved successfully!")
                else:
                    st.error("Failed to save data!")
        
        with col2:
            if st.button("📂 Load Data"):
                if load_data():
                    st.success("Data loaded successfully!")
                    st.rerun()
                else:
                    st.error("Failed to load data!")
        
        st.markdown("---")
        auto_save_enabled = st.checkbox("Enable Auto-save", value=True)
        st.session_state.auto_save_enabled = auto_save_enabled
        
        if auto_save_enabled:
            st.info("Auto-save is enabled. Data will be saved automatically.")
        else:
            st.warning("Auto-save is disabled. Remember to save manually!")
    
    # Sidebar navigation
    with st.sidebar:
        st.header("Navigation")
        menu = st.radio(
            "Choose Section:",
            ["🏠 Dashboard", 
             "🚄 Train Management", 
             "🎫 Passenger Management", 
             "🗺️ Route Management",
             "📊 Reports & Analytics"]
        )
        
        st.markdown("---")
        st.info("💡 **Tip**: Use the sidebar to navigate between different sections of the system.")
        
        # System info
        st.markdown("---")
        st.subheader("System Info")
        st.write(f"**Trains:** {len(st.session_state.trains)}")
        st.write(f"**Passengers:** {len(st.session_state.passengers)}")
        st.write(f"**Stations:** {len(st.session_state.stations)}")
        
        if os.path.exists('train_data.json'):
            file_size = os.path.getsize('train_data.json')
            st.write(f"**Data File Size:** {file_size} bytes")
    
    # Auto-save on any change
    auto_save()
    
    # Main content
    if menu == "🏠 Dashboard":
        show_dashboard()
    
    elif menu == "🚄 Train Management":
        show_train_management()
    
    elif menu == "🎫 Passenger Management":
        show_passenger_management()
    
    elif menu == "🗺️ Route Management":
        show_route_management()
    
    elif menu == "📊 Reports & Analytics":
        show_reports()

if __name__ == "__main__":
    main()