#include <iostream>
#include <vector>
#include <unordered_map>
#include <queue>
#include <stack>
#include <list>
#include <climits>
#include <string>
#include <algorithm>

using namespace std;

// Structure for Passenger - stored in linked list
struct Passenger {
    int passengerId;
    string name;
    int age;
    char gender;
    int seatNumber;
    string status; // "Confirmed" or "Waiting"
    Passenger* next;
    
    Passenger(int id, string n, int a, char g) : 
        passengerId(id), name(n), age(a), gender(g), seatNumber(-1), status("Waiting"), next(nullptr) {}
};

// Structure for Train - stored in vector
struct Train {
    int trainId;
    string trainName;
    string source;
    string destination;
    int totalSeats;
    int availableSeats;
    Passenger* passengerHead; // Head of linked list for confirmed passengers
    queue<Passenger*> waitingList; // Queue for waiting passengers
    
    Train(int id, string name, string src, string dest, int seats) : 
        trainId(id), trainName(name), source(src), destination(dest), 
        totalSeats(seats), availableSeats(seats), passengerHead(nullptr) {}
};

// Structure for Cancellation History - stored in stack
struct CancellationRecord {
    int trainId;
    int passengerId;
    string passengerName;
    int seatNumber;
    string timestamp;
    
    CancellationRecord(int tid, int pid, string name, int seat) : 
        trainId(tid), passengerId(pid), passengerName(name), seatNumber(seat) {
        // Simple timestamp - in real system, use proper time library
        timestamp = "Just now";
    }
};

// Graph structure for routes between stations
class RouteGraph {
private:
    unordered_map<string, list<pair<string, int>>> adjList; // station -> {connected_station, distance}
    
public:
    void addStation(const string& station) {
        if(adjList.find(station) == adjList.end()) {
            adjList[station] = list<pair<string, int>>();
        }
    }
    
    void addRoute(const string& source, const string& destination, int distance) {
        adjList[source].push_back({destination, distance});
        adjList[destination].push_back({source, distance}); // Assuming bidirectional routes
    }
    
    // BFS to find shortest path between stations
    // Time Complexity: O(V + E) where V is number of stations and E is number of routes
    vector<pair<string, int>> findShortestRoute(const string& start, const string& end) {
        if(adjList.find(start) == adjList.end() || adjList.find(end) == adjList.end()) {
            return {}; // Stations don't exist
        }
        
        unordered_map<string, bool> visited;
        unordered_map<string, pair<string, int>> parent; // {previous_station, distance_to_previous}
        
        queue<string> q;
        q.push(start);
        visited[start] = true;
        
        while(!q.empty()) {
            string current = q.front();
            q.pop();
            
            if(current == end) {
                // Reconstruct path
                vector<pair<string, int>> path;
                string temp = end;
                
                while(temp != start) {
                    path.insert(path.begin(), {temp, parent[temp].second});
                    temp = parent[temp].first;
                }
                path.insert(path.begin(), {start, 0});
                
                return path;
            }
            
            for(auto& neighbor : adjList[current]) {
                if(!visited[neighbor.first]) {
                    visited[neighbor.first] = true;
                    parent[neighbor.first] = {current, neighbor.second};
                    q.push(neighbor.first);
                }
            }
        }
        
        return {}; // No path found
    }
    
    void displayAllRoutes() {
        cout << "\n=== ALL TRAIN ROUTES ===" << endl;
        for(auto& station : adjList) {
            cout << "From " << station.first << ":" << endl;
            for(auto& dest : station.second) {
                cout << "  -> To " << dest.first << ", Distance: " << dest.second << " km" << endl;
            }
        }
    }
};

class TrainManagementSystem {
private:
    vector<Train> trains; // Vector to store all trains
    unordered_map<int, int> trainIndexMap; // Unordered_map for fast train search by ID
    RouteGraph routeGraph; // Graph for route management
    stack<CancellationRecord> cancellationHistory; // Stack for cancellation history
    
public:
    // Add a new train
    // Time Complexity: O(1) average case for insertion in vector and map
    void addTrain(int trainId, string trainName, string source, string destination, int totalSeats) {
        // Check if train ID already exists
        if(trainIndexMap.find(trainId) != trainIndexMap.end()) {
            cout << "Error: Train with ID " << trainId << " already exists!" << endl;
            return;
        }
        
        Train newTrain(trainId, trainName, source, destination, totalSeats);
        trains.push_back(newTrain);
        trainIndexMap[trainId] = trains.size() - 1; // Map trainId to index in vector
        
        cout << "Train added successfully!" << endl;
    }
    
    // View all trains
    // Time Complexity: O(n) where n is the number of trains
    void viewAllTrains() {
        if(trains.empty()) {
            cout << "No trains available in the system." << endl;
            return;
        }
        
        cout << "\n=== ALL TRAINS ===" << endl;
        cout << "ID\tName\t\tSource\t\tDestination\tTotal Seats\tAvailable Seats" << endl;
        cout << "------------------------------------------------------------------------" << endl;
        
        for(const auto& train : trains) {
            cout << train.trainId << "\t" << train.trainName << "\t\t" 
                 << train.source << "\t\t" << train.destination << "\t\t" 
                 << train.totalSeats << "\t\t" << train.availableSeats << endl;
        }
    }
    
    // Search train by ID
    // Time Complexity: O(1) average case due to unordered_map
    void searchTrainById(int trainId) {
        auto it = trainIndexMap.find(trainId);
        if(it != trainIndexMap.end()) {
            int index = it->second;
            const Train& train = trains[index];
            
            cout << "\n=== TRAIN DETAILS ===" << endl;
            cout << "Train ID: " << train.trainId << endl;
            cout << "Train Name: " << train.trainName << endl;
            cout << "Source: " << train.source << endl;
            cout << "Destination: " << train.destination << endl;
            cout << "Total Seats: " << train.totalSeats << endl;
            cout << "Available Seats: " << train.availableSeats << endl;
            
            // Show passenger details (linked list traversal)
            cout << "\nConfirmed Passengers in this train:" << endl;
            cout << "Passenger ID\tName\t\tAge\tGender\tSeat No.\tStatus" << endl;
            cout << "-------------------------------------------------------------------" << endl;
            
            Passenger* current = train.passengerHead;
            while(current != nullptr) {
                cout << current->passengerId << "\t\t" << current->name << "\t\t" 
                     << current->age << "\t" << current->gender << "\t" 
                     << (current->seatNumber != -1 ? to_string(current->seatNumber) : "N/A") 
                     << "\t\t" << current->status << endl;
                current = current->next;
            }
        } else {
            cout << "Train with ID " << trainId << " not found!" << endl;
        }
    }
    
    // Delete train by ID
    // Time Complexity: O(n) in worst case due to vector erase operation
    void deleteTrain(int trainId) {
        auto it = trainIndexMap.find(trainId);
        if(it != trainIndexMap.end()) {
            int index = it->second;
            
            // Free memory for passengers in this train (linked list)
            Passenger* current = trains[index].passengerHead;
            while(current != nullptr) {
                Passenger* temp = current;
                current = current->next;
                delete temp;
            }
            
            // Clear the waiting list
            while(!trains[index].waitingList.empty()) {
                delete trains[index].waitingList.front();
                trains[index].waitingList.pop();
            }
            
            // Remove from vector (shifts elements)
            trains.erase(trains.begin() + index);
            
            // Update the map indices since we removed an element
            trainIndexMap.clear();
            for(int i = 0; i < trains.size(); i++) {
                trainIndexMap[trains[i].trainId] = i;
            }
            
            cout << "Train with ID " << trainId << " deleted successfully!" << endl;
        } else {
            cout << "Train with ID " << trainId << " not found!" << endl;
        }
    }
    
    // Book ticket for a passenger
    // Uses queue for waiting list management
    // Time Complexity: O(1) for confirmed booking, O(1) for waiting list
    void bookTicket(int trainId, int passengerId, string name, int age, char gender) {
        auto it = trainIndexMap.find(trainId);
        if(it == trainIndexMap.end()) {
            cout << "Train with ID " << trainId << " does not exist!" << endl;
            return;
        }
        
        int index = it->second;
        Train& train = trains[index];
        
        // Create new passenger
        Passenger* newPassenger = new Passenger(passengerId, name, age, gender);
        
        if(train.availableSeats > 0) {
            // Assign seat and add to confirmed passengers (linked list)
            newPassenger->status = "Confirmed";
            newPassenger->seatNumber = train.totalSeats - train.availableSeats + 1;
            
            // Add to linked list
            if(train.passengerHead == nullptr) {
                train.passengerHead = newPassenger;
            } else {
                Passenger* temp = train.passengerHead;
                while(temp->next != nullptr) {
                    temp = temp->next;
                }
                temp->next = newPassenger;
            }
            
            train.availableSeats--;
            cout << "Ticket booked successfully! Seat Number: " << newPassenger->seatNumber << endl;
            cout << "Status: Confirmed" << endl;
        } else {
            // Add to waiting list (queue)
            newPassenger->status = "Waiting";
            train.waitingList.push(newPassenger);
            cout << "No seats available. Added to waiting list." << endl;
            cout << "Passenger " << name << " is on the waiting list. Position: " 
                 << train.waitingList.size() << endl;
        }
    }
    
    // Cancel ticket and move waiting list passenger if any
    // Uses stack for cancellation history
    // Time Complexity: O(n) to find passenger in linked list, O(1) to push to stack
    void cancelTicket(int trainId, int passengerId) {
        auto it = trainIndexMap.find(trainId);
        if(it == trainIndexMap.end()) {
            cout << "Train with ID " << trainId << " does not exist!" << endl;
            return;
        }
        
        int index = it->second;
        Train& train = trains[index];
        
        // Search in confirmed passengers (linked list)
        Passenger* current = train.passengerHead;
        Passenger* prev = nullptr;
        bool found = false;
        int seatNum = -1;
        string passengerName = "";
        
        while(current != nullptr) {
            if(current->passengerId == passengerId) {
                found = true;
                seatNum = current->seatNumber;
                passengerName = current->name;
                
                // Remove from linked list
                if(prev == nullptr) {
                    // First node
                    train.passengerHead = current->next;
                } else {
                    prev->next = current->next;
                }
                
                // Add to cancellation history (stack)
                cancellationHistory.push(CancellationRecord(trainId, passengerId, passengerName, seatNum));
                
                // Free memory
                delete current;
                train.availableSeats++;
                break;
            }
            prev = current;
            current = current->next;
        }
        
        if(found) {
            cout << "Ticket cancelled successfully! Seat " << seatNum << " is now available." << endl;
            
            // Move passenger from waiting list to confirmed if available
            if(!train.waitingList.empty() && train.availableSeats > 0) {
                Passenger* waitingPassenger = train.waitingList.front();
                train.waitingList.pop();
                
                waitingPassenger->status = "Confirmed";
                waitingPassenger->seatNumber = train.totalSeats - train.availableSeats + 1;
                
                // Add to confirmed passengers linked list
                if(train.passengerHead == nullptr) {
                    train.passengerHead = waitingPassenger;
                } else {
                    Passenger* temp = train.passengerHead;
                    while(temp->next != nullptr) {
                        temp = temp->next;
                    }
                    temp->next = waitingPassenger;
                }
                waitingPassenger->next = nullptr;
                train.availableSeats--;
                
                cout << "Passenger " << waitingPassenger->name << " moved from waiting list to seat " 
                     << waitingPassenger->seatNumber << endl;
            }
        } else {
            cout << "Passenger with ID " << passengerId << " not found in train " << trainId << "." << endl;
        }
    }
    
    // Add station to route graph
    void addStation(const string& station) {
        routeGraph.addStation(station);
        cout << "Station '" << station << "' added successfully." << endl;
    }
    
    // Add route between stations
    void addRoute(const string& source, const string& destination, int distance) {
        routeGraph.addRoute(source, destination, distance);
        cout << "Route added from '" << source << "' to '" << destination 
             << "' with distance " << distance << " km." << endl;
    }
    
    // Find shortest route between stations using BFS
    void findShortestRoute(const string& start, const string& end) {
        vector<pair<string, int>> path = routeGraph.findShortestRoute(start, end);
        
        if(path.empty()) {
            cout << "No route found between '" << start << "' and '" << end << "'" << endl;
            return;
        }
        
        cout << "\n=== SHORTEST ROUTE FROM '" << start << "' TO '" << end << "' ===" << endl;
        int totalDistance = 0;
        
        for(int i = 0; i < path.size(); i++) {
            if(i == 0) {
                cout << "Start: " << path[i].first << endl;
            } else {
                cout << "  -> " << path[i].first << " (Distance from previous: " << path[i].second << " km)" << endl;
                totalDistance += path[i].second;
            }
        }
        
        cout << "Total distance: " << totalDistance << " km" << endl;
    }
    
    // Display all routes
    void displayAllRoutes() {
        routeGraph.displayAllRoutes();
    }
    
    // Display cancellation history
    // Time Complexity: O(n) where n is the size of stack
    void displayCancellationHistory() {
        if(cancellationHistory.empty()) {
            cout << "No cancellation history available." << endl;
            return;
        }
        
        cout << "\n=== CANCELLATION HISTORY ===" << endl;
        cout << "Train ID\tPassenger ID\tName\t\tSeat No\t\tTime" << endl;
        cout << "----------------------------------------------------------------" << endl;
        
        // Create a temporary stack to preserve original order
        stack<CancellationRecord> tempStack = cancellationHistory;
        vector<CancellationRecord> records;
        
        // Pop all elements to vector
        while(!tempStack.empty()) {
            records.push_back(tempStack.top());
            tempStack.pop();
        }
        
        // Display in reverse order (most recent first)
        for(int i = records.size() - 1; i >= 0; i--) {
            CancellationRecord& record = records[i];
            cout << record.trainId << "\t\t" << record.passengerId << "\t\t" 
                 << record.passengerName << "\t\t" << record.seatNumber 
                 << "\t\t" << record.timestamp << endl;
        }
    }
    
    // Display waiting list for a train
    void displayWaitingList(int trainId) {
        auto it = trainIndexMap.find(trainId);
        if(it == trainIndexMap.end()) {
            cout << "Train with ID " << trainId << " does not exist!" << endl;
            return;
        }
        
        int index = it->second;
        Train& train = trains[index];
        
        if(train.waitingList.empty()) {
            cout << "No passengers in waiting list for train " << trainId << endl;
            return;
        }
        
        cout << "\n=== WAITING LIST FOR TRAIN " << trainId << " ===" << endl;
        cout << "Position\tPassenger ID\tName\t\tAge\tGender" << endl;
        cout << "--------------------------------------------------------" << endl;
        
        // Create temporary queue to preserve original
        queue<Passenger*> tempQueue = train.waitingList;
        int position = 1;
        
        while(!tempQueue.empty()) {
            Passenger* p = tempQueue.front();
            cout << position << "\t\t" << p->passengerId << "\t\t" 
                 << p->name << "\t\t" << p->age << "\t" << p->gender << endl;
            tempQueue.pop();
            position++;
        }
    }
    
    // Display menu
    void displayMenu() {
        cout << "\n========================================" << endl;
        cout << "      TRAIN MANAGEMENT SYSTEM" << endl;
        cout << "========================================" << endl;
        cout << "1. Add Train" << endl;
        cout << "2. View All Trains" << endl;
        cout << "3. Search Train by ID" << endl;
        cout << "4. Delete Train" << endl;
        cout << "5. Book Ticket" << endl;
        cout << "6. Cancel Ticket" << endl;
        cout << "7. Add Station" << endl;
        cout << "8. Add Route" << endl;
        cout << "9. Find Shortest Route" << endl;
        cout << "10. Display All Routes" << endl;
        cout << "11. Display Waiting List" << endl;
        cout << "12. Display Cancellation History" << endl;
        cout << "0. Exit" << endl;
        cout << "========================================" << endl;
        cout << "Enter your choice: ";
    }
    
    // Run the menu-driven system
    void run() {
        int choice;
        
        while(true) {
            displayMenu();
            cin >> choice;
            
            switch(choice) {
                case 1: {
                    int trainId, totalSeats;
                    string trainName, source, destination;
                    
                    cout << "Enter Train ID: ";
                    cin >> trainId;
                    cout << "Enter Train Name: ";
                    cin.ignore();
                    getline(cin, trainName);
                    cout << "Enter Source: ";
                    getline(cin, source);
                    cout << "Enter Destination: ";
                    getline(cin, destination);
                    cout << "Enter Total Seats: ";
                    cin >> totalSeats;
                    
                    addTrain(trainId, trainName, source, destination, totalSeats);
                    break;
                }
                
                case 2:
                    viewAllTrains();
                    break;
                    
                case 3: {
                    int trainId;
                    cout << "Enter Train ID to search: ";
                    cin >> trainId;
                    searchTrainById(trainId);
                    break;
                }
                
                case 4: {
                    int trainId;
                    cout << "Enter Train ID to delete: ";
                    cin >> trainId;
                    deleteTrain(trainId);
                    break;
                }
                
                case 5: {
                    int trainId, passengerId, age;
                    string name;
                    char gender;
                    
                    cout << "Enter Train ID: ";
                    cin >> trainId;
                    cout << "Enter Passenger ID: ";
                    cin >> passengerId;
                    cout << "Enter Passenger Name: ";
                    cin.ignore();
                    getline(cin, name);
                    cout << "Enter Age: ";
                    cin >> age;
                    cout << "Enter Gender (M/F/O): ";
                    cin >> gender;
                    
                    bookTicket(trainId, passengerId, name, age, gender);
                    break;
                }
                
                case 6: {
                    int trainId, passengerId;
                    cout << "Enter Train ID: ";
                    cin >> trainId;
                    cout << "Enter Passenger ID to cancel ticket: ";
                    cin >> passengerId;
                    
                    cancelTicket(trainId, passengerId);
                    break;
                }
                
                case 7: {
                    string station;
                    cout << "Enter Station Name: ";
                    cin.ignore();
                    getline(cin, station);
                    addStation(station);
                    break;
                }
                
                case 8: {
                    string source, destination;
                    int distance;
                    
                    cin.ignore(); // Clear buffer
                    cout << "Enter Source Station: ";
                    getline(cin, source);
                    cout << "Enter Destination Station: ";
                    getline(cin, destination);
                    cout << "Enter Distance (km): ";
                    cin >> distance;
                    
                    addRoute(source, destination, distance);
                    break;
                }
                
                case 9: {
                    string start, end;
                    cout << "Enter Starting Station: ";
                    cin.ignore();
                    getline(cin, start);
                    cout << "Enter Ending Station: ";
                    getline(cin, end);
                    
                    findShortestRoute(start, end);
                    break;
                }
                
                case 10:
                    displayAllRoutes();
                    break;
                    
                case 11: {
                    int trainId;
                    cout << "Enter Train ID: ";
                    cin >> trainId;
                    displayWaitingList(trainId);
                    break;
                }
                
                case 12:
                    displayCancellationHistory();
                    break;
                    
                case 0:
                    cout << "Thank you for using Train Management System!" << endl;
                    return;
                    
                default:
                    cout << "Invalid choice! Please enter a number between 0-12." << endl;
                    break;
            }
        }
    }
};

int main() {
    TrainManagementSystem tms;
    
    // Add some sample stations for demonstration
    tms.addStation("New Delhi");
    tms.addStation("Jaipur");
    tms.addStation("Ahmedabad");
    tms.addStation("Mumbai");
    tms.addStation("Chennai");
    tms.addStation("Kolkata");
    
    // Add some sample routes
    tms.addRoute("New Delhi", "Jaipur", 250);
    tms.addRoute("New Delhi", "Ahmedabad", 800);
    tms.addRoute("Ahmedabad", "Mumbai", 500);
    tms.addRoute("New Delhi", "Kolkata", 1400);
    tms.addRoute("New Delhi", "Chennai", 2100);
    tms.addRoute("Mumbai", "Chennai", 1300);
    
    cout << "Welcome to Train Management System!" << endl;
    cout << "Sample stations and routes have been added for demonstration." << endl;
    
    tms.run();
    
    return 0;
}