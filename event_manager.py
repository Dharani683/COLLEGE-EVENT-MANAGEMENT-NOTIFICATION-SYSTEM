import csv
import datetime
import os
import random

# --- Configuration ---
DATA_FILE = 'events.csv'
FIELDNAMES = ['ID', 'Title', 'Date', 'Time', 'Location', 'Description']

class Event:
    """Represents a single college event."""
    def __init__(self, event_id, title, date, time, location, description):
        self.id = event_id
        self.title = title
        self.date = date
        self.time = time
        self.location = location
        self.description = description

    def __str__(self):
        """String representation for printing."""
        return (f"ID: {self.id} | Title: {self.title}\n"
                f"   Date: {self.date} @ {self.time}\n"
                f"   Location: {self.location}\n"
                f"   Description: {self.description[:50]}...") # Snippet of description

    def to_dict(self):
        """Returns the event data as a dictionary for CSV writing."""
        return {
            'ID': self.id,
            'Title': self.title,
            'Date': self.date,
            'Time': self.time,
            'Location': self.location,
            'Description': self.description
        }
        # --- Utility Functions ---

def _load_events():
    """Reads all events from the CSV file."""
    events = []
    # Check if file exists and has content beyond header
    if not os.path.exists(DATA_FILE) or os.path.getsize(DATA_FILE) == 0:
        return events
        
    try:
        with open(DATA_FILE, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Create an Event object from the CSV row data
                event = Event(
                    event_id=row['ID'], 
                    title=row['Title'], 
                    date=row['Date'], 
                    time=row['Time'], 
                    location=row['Location'], 
                    description=row['Description']
                )
                events.append(event)
    except Exception as e:
        print(f"Error loading events: {e}")
    return events

def _save_events(events):
    """Writes all current events back to the CSV file."""
    try:
        with open(DATA_FILE, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader() # Write the header row
            for event in events:
                writer.writerow(event.to_dict())
    except Exception as e:
        print(f"Error saving events: {e}")

# --- Event Management Functions ---

def add_event(title, date, time, location, description):
    """Adds a new event and saves the updated list. Returns the new event ID."""
    events = _load_events()
    
    # Generate a unique ID (simple random integer for this example)
    new_id = str(random.randint(1000, 9999))
    while any(e.id == new_id for e in events): # Check for uniqueness
        new_id = str(random.randint(1000, 9999))

    new_event = Event(new_id, title, date, time, location, description)
    events.append(new_event)
    _save_events(events)
    print(f"✅ Event '{title}' added successfully with ID: {new_id}.")
    return new_id


def view_events():
    """Displays all current events."""
    events = _load_events()
    if not events:
        print("😢 No events are currently scheduled.")
        return

    print("\n--- Upcoming College Events ---")
    for event in events:
        print(event)
        print("-" * 20)
    print("-------------------------------\n")


def delete_event(event_id):
    """Deletes an event by its ID. Returns True if deleted, False if not found."""
    events = _load_events()
    initial_count = len(events)
    
    # Ensure comparing strings
    event_id = str(event_id)
    # Filter out the event to be deleted
    updated_events = [e for e in events if str(e.id) != event_id]

    if len(updated_events) < initial_count:
        _save_events(updated_events)
        print(f"🗑️ Event with ID {event_id} successfully deleted.")
        return True
    else:
        print(f"❌ Event with ID {event_id} not found.")
        return False
# --- Notification Logic ---

def check_for_notifications():
    """Checks for events happening within the next 7 days and prints a notification."""
    events = _load_events()
    today = datetime.datetime.now().date()
    notification_count = 0

    print("\n--- Notifications ---")
    
    for event in events:
        try:
            # Convert the event date string to a date object
            event_date = datetime.datetime.strptime(event.date, '%Y-%m-%d').date()
            time_difference = event_date - today
            
            # Check if the event is today or within the next week (7 days)
            if 0 <= time_difference.days <= 7:
                print(f"🔔 **REMINDER**: '{event.title}' is on {event.date}!")
                notification_count += 1
        except ValueError:
            print(f"Warning: Invalid date format for event ID {event.id}.")

    if notification_count == 0:
        print("✅ All quiet! No major events coming up this week.")
    print("---------------------\n")


def get_events():
    """Returns a list of Event objects (helper for web UI)."""
    return _load_events()

def get_events_dicts():
    """Returns list of events as dictionaries (for JSON responses)."""
    return [e.to_dict() for e in _load_events()]

def _ensure_data_file_with_samples():
    """Create the CSV with header and some sample events if it doesn't exist or is empty."""
    if not os.path.exists(DATA_FILE) or os.path.getsize(DATA_FILE) == 0:
        sample_events = [
            Event('1001', 'Annual Tech Fest', '2025-11-15', '10:00', 'Main Auditorium', 'Tech talks, workshops and competitions'),
            Event('1002', 'Inter-College Debate', '2025-11-20', '14:00', 'Conference Hall', 'Debate between colleges'),
            Event('1003', 'Sports Day', '2025-12-05', '09:00', 'Sports Ground', 'Athletics and games')
        ]
        _save_events(sample_events)

# ensure sample data exists on import (safe: won't overwrite existing file)
_ensure_data_file_with_samples()

# --- Main Application Loop ---

def run_system():
    """The main function to run the Event Management System."""
    print("✨ Welcome to the College Event Management & Notification System ✨")

    while True:
        print("\nWhat would you like to do?")
        print("1. Add a New Event")
        print("2. View All Events")
        print("3. Delete an Event")
        print("4. Check Notifications (Upcoming Events)")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            print("\n--- Add New Event ---")
            title = input("Title: ")
            # Use YYYY-MM-DD format for easy sorting and date math
            date = input("Date (YYYY-MM-DD): ") 
            time = input("Time (HH:MM): ")
            location = input("Location: ")
            description = input("Description: ")
            add_event(title, date, time, location, description)
            
        elif choice == '2':
            view_events()
            
        elif choice == '3':
            event_id = input("Enter the ID of the event to delete: ")
            delete_event(event_id)

        elif choice == '4':
            check_for_notifications()

        elif choice == '5':
            print("👋 Thank you for using the system. Goodbye!")
            break

        else:
            print("🚫 Invalid choice. Please select a number between 1 and 5.")


# Run the application when the script is executed
if __name__ == '__main__':
    run_system()
