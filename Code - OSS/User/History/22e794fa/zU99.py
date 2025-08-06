class CreditCard:
    """A consumer credit card."""
    def __init__(self, customer, bank, acnt, limit):
        """Create a new CreditCard instance.

        The initial balance is zero.

        customer    the name of the customer (e.g. John Bowman)
        bank        the name of the bank (e.g. California Savings)
        acnt        the account identifier (e.g. 5391 0375 9387 5309)
        limit       credit limit (measured in dollars)
        """
        