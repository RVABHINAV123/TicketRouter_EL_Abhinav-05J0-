"""Synthetic examples for the public lab. No tickets are read from the training set."""

EXAMPLES = [
    ("Duplicate invoice", "My card was charged twice for this subscription. Please check the invoice and refund the duplicate payment."),
    ("Password reset link", "The link in my password reset email has expired. Could you send a new link?"),
    ("Wrong size delivered", "I ordered a medium jacket but received a small. How do I exchange it for the size I ordered?"),
    ("Printer offline", "Our office printer disappeared from the network after the last driver update. I cannot add it back."),
    ("Product compatibility", "Does the latest version of the software work with an older tablet? Please share the minimum system requirements."),
    ("Delivery update", "The parcel tracking page has not changed since Monday. Can you confirm the expected delivery date?"),
    ("VPN connection error", "I cannot connect to the corporate VPN. The client reports a network authentication error after I enter my credentials."),
    ("Monthly billing issue", "The renewal invoice shows the annual subscription price even though I selected monthly billing."),
    ("Return label", "Please send a prepaid shipping label and the instructions to return a damaged order."),
    ("Checkout keeps freezing", "The mobile app crashes every time I try to complete checkout. I have updated it and restarted my phone twice."),
    ("Spare parts", "Can I purchase a replacement battery for this product separately? I need the product specification and part number."),
    ("Cancel my order", "I placed an order by mistake. Please cancel it before it ships and confirm the cancellation."),
    ("Tax receipt missing", "I have a payment confirmation but no tax invoice. Please send the receipt for the most recent payment."),
    ("File server permissions", "New members of the design team cannot access the shared folder. Can you grant the group read access?"),
    ("Refund status", "My return was delivered to your warehouse last week. When will the refund appear on my original payment method?"),
    ("Installation fails", "The installer stops at ninety percent and displays error 504. I cleared the cache and downloaded the package again."),
    ("Warranty question", "Does the standard warranty cover a faulty charging port? Please explain the warranty period and repair options."),
    ("Change delivery window", "I would like to reschedule my delivery to next week. Are afternoon delivery slots available?"),
    ("Email synchronization", "My work inbox is no longer syncing on the laptop. New mail is visible on the web but the desktop application is out of date."),
    ("Upgrade subscription", "What is the difference in price between the monthly and annual plans? I want to upgrade at the next billing cycle."),
    ("Incorrect item", "I received headphones instead of a keyboard. Please arrange an exchange and a courier pickup."),
    ("Wireless connection", "My router keeps dropping its wireless connection. I have checked the cables and updated the firmware."),
    ("Setup instructions", "Could you send instructions for connecting the device to a second display?"),
    ("Account access", "I cannot log in to my account. Can you help me regain access?"),
]


def sample_tickets():
    for index, (subject, description) in enumerate(EXAMPLES):
        yield dict(subject=subject, description=description, customer_name="Demo Student",
                   customer_email="student@example.com", priority=("High", "Medium", "Low", "Medium")[index % 4])
