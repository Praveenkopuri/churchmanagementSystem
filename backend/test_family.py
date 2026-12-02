'''from backend.services.family_services import register_family

family_id = register_family(
    "Praveen Family",
    "9301890867",
    "Hyderabad"
)

print("Family registered successfully!")
print("Family ID:", family_id)'''
'''from backend.services.family_services import get_all_families

families = get_all_families()

for family in families:
    print(family)'''
"""from backend.services.family_services import get_family_by_id

family = get_family_by_id(3)

print("Family Details:")
print(family)"""
'''from backend.services.family_services import update_family_address, get_family_by_id

update_family_address(3, "Amalapuram")

family = get_family_by_id(3)
print("Updated Family Details:")
print(family)'''
from backend.services.family_services import update_family_phone,get_family_by_id
update_family_phone(3,9391932019)
family = get_family_by_id(3)
print(family)