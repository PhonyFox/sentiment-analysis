import random
import string
from typing import List

existing_ids = set()
groups: List['Group'] = []

def generate_random_id(length=6) -> str:
    chars = string.ascii_uppercase + string.digits
    return ''.join(random.choices(chars, k=length))

def generate_unique_id(length=6) -> str:
    while True:
        new_id = generate_random_id(length)
        if new_id not in existing_ids:
            existing_ids.add(new_id)
            return new_id

class Expense:
    def __init__(self, payer_id: int, amount: int, debtors: dict[int, int]):
        self.payer_id = payer_id
        self.amount = amount
        self.debtors = debtors

class Group:
    def __init__(self, group_name: str, group_owner_id: int):
        self.group_id = generate_unique_id()
        self.group_name = group_name
        self.group_owner_id = group_owner_id
        self.members: List[int] = [group_owner_id]
        self.expenses: List[Expense] = []

    def add_member(self, member_id: int):
        if member_id not in self.members:
            self.members.append(member_id)

    def remove_member(self, member_id: int):
        if member_id in self.members:
            self.members.remove(member_id)

    def is_member(self, member_id: int) -> bool:
        return member_id in self.members

    def all_members(self) -> List[int]:
        return list(self.members)

    def add_expense(self, payer_id: int, amount: int, debtors: dict[int, int]):
        self.expenses.append(Expense(payer_id, amount, debtors))

    def get_expenses(self) -> List[Expense]:
        return self.expenses

def add_group(group_name: str, group_owner_id: int):
    if any(g.group_name.lower() == group_name.lower() for g in groups):
        return
    groups.append(Group(group_name, group_owner_id))

def is_there_this_group(group_name: str) -> bool:
    return any(g.group_name.lower() == group_name.lower() for g in groups)

def get_group_by_id(group_id: str) -> Group:
    for g in groups:
        if g.group_id.lower() == group_id.lower():
            return g
    return None

def get_group_by_name(group_name: str) -> Group:
    for g in groups:
        if g.group_name.lower() == group_name.lower():
            return g
    return None

def get_user_groups(user_id: int) -> List[Group]:
    return [g for g in groups if g.is_member(user_id)]
