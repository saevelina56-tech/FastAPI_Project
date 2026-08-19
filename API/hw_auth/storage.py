from typing import Optional, List
from models import AccountBase

accounts = []

def find_account_by_username(username: str) -> Optional[AccountBase]:
    for account in accounts:
        if account.username == username:
            return account
    return None

def create_account(username: str, password: str, role: str, email: str) -> AccountBase:
    account = AccountBase(
        username=username,
        password=password,
        role=role,
        email=email
    )
    accounts.append(account)
    return account

def get_all_accounts() -> List[AccountBase]:
    return accounts