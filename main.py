
import sqlite3
import os


# Store database inside the NetPulse folder
DB_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "netpulse.db"
)


# Class representing a network issue
class NetworkIssue:
    def __init__(self, issue_id, category, description, severity, status="Open"):
        self.issue_id = issue_id
        self.category = category
        self.description = description
        self.severity = severity
        self.status = status

    def display(self):
        print("\n------------------------------")
        print("Issue ID:", self.issue_id)
        print("Category:", self.category)
        print("Description:", self.description)
        print("Severity:", self.severity)
        print("Status:", self.status)
        print("------------------------------")


# Connect to database and create table
def connect_database():
    connection = sqlite3.connect(DB_PATH)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS issues (
            issue_id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT NOT NULL,
            description TEXT NOT NULL,
            severity TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Open'
        )
    """)

    connection.commit()
    return connection


# Register a new network issue
def register_issue(connection):
    print("\n--- Register Network Issue ---")

    category = input("Enter issue category: ").strip()
    description = input("Describe the issue: ").strip()

    if not category or not description:
        print("Category and description cannot be empty.")
        return

    print("\nSelect Severity:")
    print("1. Low")
    print("2. Medium")
    print("3. High")

    severity_options = {
        "1": "Low",
        "2": "Medium",
        "3": "High"
    }

    choice = input("Enter choice (1/2/3 or Low/Medium/High): ").strip()

    # Accept both numbers and severity names
    if choice.lower() in ["low", "medium", "high"]:
        choice = str(
            {"low": 1, "medium": 2, "high": 3}[choice.lower()]
        )

    if choice not in severity_options:
        print("Invalid severity choice. Please try again.")
        return

    issue = NetworkIssue(
        None,
        category,
        description,
        severity_options[choice]
    )

    cursor = connection.execute("""
        INSERT INTO issues (category, description, severity, status)
        VALUES (?, ?, ?, ?)
    """, (
        issue.category,
        issue.description,
        issue.severity,
        issue.status
    ))

    connection.commit()

    print("\nIssue registered successfully!")
    print("Assigned Issue ID:", cursor.lastrowid)


# View all registered issues
def view_issues(connection):
    print("\n--- All Network Issues ---")

    cursor = connection.execute("""
        SELECT issue_id, category, description, severity, status
        FROM issues
        ORDER BY issue_id
    """)

    records = cursor.fetchall()

    if not records:
        print("No issues registered yet.")
        return

    for record in records:
        issue = NetworkIssue(*record)
        issue.display()


# Search for an issue by ID
def search_issue(connection):
    print("\n--- Search Network Issue ---")

    try:
        issue_id = int(input("Enter Issue ID: "))
    except ValueError:
        print("Please enter a valid numeric ID.")
        return

    cursor = connection.execute("""
        SELECT issue_id, category, description, severity, status
        FROM issues
        WHERE issue_id = ?
    """, (issue_id,))

    record = cursor.fetchone()

    if record:
        issue = NetworkIssue(*record)
        issue.display()
    else:
        print("Issue not found.")


# Update issue status
def update_status(connection):
    print("\n--- Update Issue Status ---")

    try:
        issue_id = int(input("Enter Issue ID: "))
    except ValueError:
        print("Please enter a valid numeric ID.")
        return

    cursor = connection.execute(
        "SELECT issue_id FROM issues WHERE issue_id = ?",
        (issue_id,)
    )

    if cursor.fetchone() is None:
        print("Issue not found.")
        return

    print("\nSelect New Status:")
    print("1. Open")
    print("2. In Progress")
    print("3. Resolved")

    status_options = {
        "1": "Open",
        "2": "In Progress",
        "3": "Resolved"
    }

    choice = input("Enter choice (1/2/3): ").strip()

    if choice not in status_options:
        print("Invalid status choice.")
        return

    connection.execute("""
        UPDATE issues
        SET status = ?
        WHERE issue_id = ?
    """, (status_options[choice], issue_id))

    connection.commit()

    print("Issue status updated successfully!")


# Main application
def main():
    connection = connect_database()

    print("\n================================")
    print("       Welcome to NetPulse")
    print("   Network Issue Tracker")
    print("================================")

    try:
        while True:
            print("\n1. Register Network Issue")
            print("2. View All Issues")
            print("3. Search Issue")
            print("4. Update Issue Status")
            print("5. Exit")

            choice = input("\nEnter your choice: ").strip()

            if choice == "1":
                register_issue(connection)

            elif choice == "2":
                view_issues(connection)

            elif choice == "3":
                search_issue(connection)

            elif choice == "4":
                update_status(connection)

            elif choice == "5":
                print("\nThank you for using NetPulse!")
                break

            else:
                print("Invalid choice. Please try again.")

    finally:
        connection.close()
        print("Database connection closed.")


if __name__ == "__main__":
    main()
