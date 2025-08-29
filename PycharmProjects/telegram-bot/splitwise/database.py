import random
import string
from typing import List

existing_ids = set()
groups = set()

def generate_random_id(length=6) -> str:
    chars = string.ascii_uppercase + string.digits
    return ''.join(random.choices(chars, k=length))

def generate_unique_id(length=6) -> str:
    while True:
        new_id = generate_random_id(length)
        if new_id not in existing_ids:
            existing_ids.add(new_id)
            return new_id

class Subgroup:
    def __init__(self, subgroup_name: str, subgroup_owner_id: int):
        self.subgroup_id = generate_unique_id(8)
        self.subgroup_name = subgroup_name
        self.subgroup_owner_id = subgroup_owner_id
        self.members: List[int] = [subgroup_owner_id]

    def add_member(self, member_id: int):
        if member_id not in self.members:
            self.members.append(member_id)

    def remove_member(self, member_id: int):
        if member_id in self.members:
            self.members.remove(member_id)

    def is_member(self, member_id: int) -> bool:
        return member_id in self.members

    def member_count(self) -> int:
        return len(self.members)

    def __str__(self):
        return f"Subgroup {self.subgroup_name} ({self.subgroup_id}) with members: {self.members}"


class Group:
    def __init__(self, group_name: str, group_owner_id: int):
        self.group_id = generate_unique_id()
        self.group_name = group_name
        self.group_owner_id = group_owner_id
        self.members: List[int] = [group_owner_id]
        self.sub_groups: List[Subgroup] = []

    def add_member(self, member_id: int):
        if member_id not in self.members:
            self.members.append(member_id)

    def remove_member(self, member_id: int):
        if member_id in self.members:
            self.members.remove(member_id)

    def is_member(self, member_id: int) -> bool:
        return member_id in self.members

    def add_sub_group(self, sub_group: Subgroup):
        if sub_group not in self.sub_groups:
            self.sub_groups.append(sub_group)

    def remove_sub_group(self, sub_group: Subgroup):
        if sub_group in self.sub_groups:
            self.sub_groups.remove(sub_group)

    def is_member_in_any(self, member_id: int) -> bool:
        if member_id in self.members:
            return True
        for sub in self.sub_groups:
            if sub.is_member(member_id):
                return True
        return False

    def move_member_to_subgroup(self, member_id: int, sub_group: Subgroup):
        if member_id in self.members and sub_group in self.sub_groups:
            sub_group.add_member(member_id)

    def member_count(self) -> int:
        return len(self.members)

    def all_members(self) -> List[int]:
        all_mem = set(self.members)
        for sub in self.sub_groups:
            all_mem.update(sub.members)
        return list(all_mem)

    def __str__(self):
        return f"Group {self.group_name} ({self.group_id}) with members: {self.members} and {len(self.sub_groups)} subgroups"


def add_group(group_name: str, group_owner_id: int):
    if any(g.group_name.lower() == group_name.lower() for g in groups):
        return
    groups.add(Group(group_name, group_owner_id))


def is_there_this_group(group_name: str):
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
    return list(filter(lambda g: g.is_member(user_id), groups))