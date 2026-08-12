import pytest

from src.student_account.account import BankAccount

# --- Initialization Tests ---


def test_valid_initialization():
    account = BankAccount("Alice", 100.0)
    assert account.owner == "Alice"
    assert account.balance == 100.0
    assert account.transaction_count == 0


def test_initialization_default_balance():
    account = BankAccount("Bob")
    assert account.balance == 0.0


def test_initialization_empty_owner():
    with pytest.raises(ValueError, match="Owner name cannot be empty."):
        BankAccount("   ")


def test_initialization_negative_balance():
    with pytest.raises(ValueError, match="Opening balance cannot be negative."):
        BankAccount("Charlie", -10.0)


# --- Deposit Tests ---


def test_valid_deposit():
    account = BankAccount("Alice", 50.0)
    new_balance = account.deposit(25.0)
    assert new_balance == 75.0
    assert account.balance == 75.0
    assert account.transaction_count == 1


def test_invalid_deposit_amount():
    account = BankAccount("Alice", 50.0)
    with pytest.raises(ValueError, match="Amount must be greater than zero."):
        account.deposit(-5.0)


# --- Withdrawal Tests ---


def test_valid_withdrawal():
    account = BankAccount("Alice", 100.0)
    new_balance = account.withdraw(40.0)
    assert new_balance == 60.0
    assert account.balance == 60.0
    assert account.transaction_count == 1


def test_withdrawal_insufficient_funds():
    account = BankAccount("Alice", 50.0)
    with pytest.raises(ValueError, match="Insufficient funds."):
        account.withdraw(60.0)


# --- Transfer Tests ---


def test_valid_transfer():
    sender = BankAccount("Sender", 100.0)
    receiver = BankAccount("Receiver", 20.0)

    new_sender_balance = sender.transfer_to(receiver, 40.0)

    assert new_sender_balance == 60.0
    assert sender.balance == 60.0
    assert receiver.balance == 60.0
    assert sender.transaction_count == 1
    assert receiver.transaction_count == 1


def test_transfer_invalid_target_type():
    sender = BankAccount("Sender", 100.0)
    with pytest.raises(TypeError, match="Target must be a BankAccount."):
        sender.transfer_to("Not A Bank Account Object", 40.0)


# --- Monthly Interest Tests ---


def test_valid_monthly_interest():
    account = BankAccount("Alice", 1200.0)
    interest_earned = account.monthly_interest(0.12)  # 12% annual rate -> 1% monthly

    assert interest_earned == 12.0
    assert account.balance == 1212.0
    assert account.transaction_count == 1


def test_invalid_interest_rate():
    account = BankAccount("Alice", 100.0)
    with pytest.raises(ValueError, match="Annual rate cannot be negative."):
        account.monthly_interest(-0.05)


# --- Statement Tests ---


def test_statement_no_transactions():
    account = BankAccount("Alice", 100.0)
    expected_statement = (
        "Owner: Alice\nBalance: 100.00\nTransactions: 0\nNo transactions."
    )
    assert account.statement() == expected_statement


def test_statement_with_transactions():
    account = BankAccount("Bob", 100.0)
    account.deposit(50.0)

    expected_statement = "Owner: Bob\nBalance: 150.00\nTransactions: 1"
    assert account.statement() == expected_statement
