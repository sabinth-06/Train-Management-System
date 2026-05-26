# TRAIN MANAGEMENT SYSTEM

A comprehensive menu-driven C++ program for train management using core data structures.

## 🚆 FEATURES

### Data Structures Implemented:
- **Vector** → Store train details
- **Linked List** → Store confirmed passenger details
- **Queue** → Manage waiting list for ticket booking
- **Stack** → Maintain ticket cancellation history
- **Unordered Map** → Fast train search by train ID
- **Graph (Adjacency List)** → Train routes between stations

### Core Functionality:

#### 1. Train Management
- ✅ Add new trains
- ✅ View all trains
- ✅ Search train by ID (O(1) average time)
- ✅ Delete trains

#### 2. Passenger & Ticket Management
- ✅ Book tickets with seat allocation
- ✅ Automatic waiting list management when seats are full
- ✅ Cancel tickets
- ✅ Automatic movement of waiting list passengers to confirmed seats
- ✅ Cancellation history tracking

#### 3. Route Management
- ✅ Add stations
- ✅ Add routes between stations
- ✅ Display all routes
- ✅ Find shortest route using BFS (O(V + E))

## 📋 MENU OPTIONS

1. Add Train
2. View All Trains
3. Search Train by ID
4. Delete Train
5. Book Ticket
6. Cancel Ticket
7. Add Station
8. Add Route
9. Find Shortest Route
10. Display All Routes
11. Display Waiting List
12. Display Cancellation History
0. Exit

## 🚀 COMPILATION & EXECUTION

### Method 1: Using g++ (Recommended)
```bash
g++ -std=c++11 train_management_system.cpp -o train_management_system.exe
train_management_system.exe
```

### Method 2: Using Visual Studio
1. Create new C++ project
2. Add the train_management_system.cpp file
3. Build and run

### Method 3: Using Online Compiler
Copy the code to any online C++ compiler like:
- repl.it
- onlinegdb.com
- programiz.com

## 🎯 SAMPLE USAGE

The program comes with pre-loaded sample data:
- **Stations**: New Delhi, Jaipur, Ahmedabad, Mumbai, Chennai, Kolkata
- **Routes**: Multiple routes with distances between major cities

### Example Operations:

1. **Add a Train**:
   - Train ID: 101
   - Name: Rajdhani Express
   - Source: New Delhi
   - Destination: Mumbai
   - Total Seats: 20

2. **Book Tickets**:
   - Book for passengers until seats are full
   - Additional bookings go to waiting list

3. **Find Routes**:
   - Search shortest path between any two stations

## 📊 TIME COMPLEXITIES

| Operation | Time Complexity | Data Structure Used |
|-----------|----------------|-------------------|
| Add Train | O(1) average | Vector + Unordered Map |
| Search Train | O(1) average | Unordered Map |
| Book Ticket (Confirmed) | O(n) worst | Linked List insertion |
| Book Ticket (Waiting) | O(1) | Queue |
| Cancel Ticket | O(n) | Linked List search |
| Find Shortest Route | O(V + E) | Graph BFS |
| Display Waiting List | O(n) | Queue traversal |

## 🎓 COLLEGE PROJECT READY

This project is perfect for:
- **Mini-project submission**
- **Viva examination**
- **Data Structures practical**
- **Object-Oriented Programming concepts**

### Key Learning Points:
- Implementation of all major data structures
- Real-world problem solving
- Menu-driven interface design
- Memory management
- Time complexity analysis
- Clean code practices

## 📝 NOTES FOR VIVA

**Q: Why use vector for trains?**
A: Vector provides dynamic array functionality with O(1) random access and efficient memory usage.

**Q: Why linked list for passengers?**
A: Linked list allows efficient insertion/deletion in the middle and dynamic size management.

**Q: Why queue for waiting list?**
A: Queue follows FIFO principle, perfect for first-come-first-served ticket allocation.

**Q: Why stack for cancellation history?**
A: Stack provides LIFO behavior, showing most recent cancellations first.

**Q: Why unordered_map for train search?**
A: Provides O(1) average time complexity for lookups compared to O(n) in linear search.

**Q: Why graph for routes?**
A: Graph naturally represents connections between stations and enables shortest path algorithms.

## 🛠️ REQUIREMENTS

- C++11 or higher compiler
- Standard library only (no external dependencies)
- Console/terminal environment

## 📄 FILE STRUCTURE

```
train_management_system.cpp
├── Includes and headers
├── Passenger struct (Linked List node)
├── Train struct (with linked list head and queue)
├── CancellationRecord struct (Stack element)
├── RouteGraph class (Graph implementation)
├── TrainManagementSystem class (Main logic)
└── main() function
```

## ✅ VALIDATION

The code has been designed to:
- Handle edge cases (empty trains, no seats, etc.)
- Provide meaningful error messages
- Manage memory properly (no leaks)
- Follow clean coding practices
- Include comprehensive comments

## 🎉 ENJOY LEARNING!

This project demonstrates practical application of data structures in a real-world scenario. Perfect for understanding how theoretical concepts translate to actual software development!