class TicketStack:
    def __init__(self):
        self.tickets = []

    # 1. Push a ticket ID whenever a ticket is booked
    def book_ticket(self, ticket_id):
        self.tickets.append(ticket_id)
        print(f"Ticket {ticket_id} booked.")

    # 2. Display all booked ticket IDs (latest to oldest, or in stack order)
    def display_tickets(self):
        if not self.tickets:
            print("No booked tickets.")
            return
        print("Booked ticket IDs (bottom -> top):", self.tickets)

    # 3 & 4. Cancel the most recently booked ticket and return/display its ID
    def cancel_latest_ticket(self):
        if not self.tickets:
            print("No tickets to cancel.")
            return None
        cancelled_id = self.tickets.pop()
        print(f"Cancelled ticket ID: {cancelled_id}")
        return cancelled_id

    # 5. Search for a particular ticket ID
    def search_ticket(self, ticket_id):
        return ticket_id in self.tickets

    # 6. Display total number of booked tickets
    def total_tickets(self):
        count = len(self.tickets)
        print(f"Total booked tickets: {count}")
        return count


# Example usage
res = TicketStack()
res.book_ticket("TKT101")
res.book_ticket("TKT102")
res.book_ticket("TKT103")
res.display_tickets()
print("Is TKT102 booked?", res.search_ticket("TKT102"))
res.cancel_latest_ticket()
res.total_tickets()