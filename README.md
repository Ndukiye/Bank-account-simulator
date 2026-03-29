# PyBank — CLI Banking System

A command-line banking system built in Python demonstrating OOP principles 
including inheritance, method overriding, and encapsulation.

## Features
- Create savings and current accounts
- Deposit, withdraw, and transfer between accounts
- Savings accounts enforce minimum balance and apply interest
- Current accounts support configurable overdraft limits
- Transaction history per session
- Data persists across sessions via JSON storage

Run:
python main.py

## Project Structure
main.py       — menu and user interaction
accounts.py   — BankAccount, SavingsAccount, CurrentAccount classes
storage.py    — JSON read/write operations

## Known Issues
- Transaction history does not persist across sessions yet
- Recipient balance not updated on transfer

## Contributing
Contributions and forks are welcome.
1. Fork the repository
2. Create a branch: git checkout -b feature/your-feature
3. Commit your changes: git commit -m "add your feature"
4. Push to your branch: git push origin feature/your-feature
5. Open a pull request

## Roadmap
- Persist transaction history to JSON
- Update recipient balance on transfer
- Add account deletion
- Add admin view showing all accounts

## License
MIT License — free to use, modify, and distribute.
