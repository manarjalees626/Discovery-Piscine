#!/usr/bin/env python3

def array_of_names(persons):
    names = []
    for first, last in persons.items():  #الدالة ()items. تمرّ على القاموس (dictionary) وتعطيك الاسم الأول واسم العائلة معاً.
        full_name = first.capitalize() + " " + last.capitalize()
        names.append(full_name)         #الدالة ()append. تضيف كل اسم كامل إلى القائمة (list).
    return names

persons = {
    "jean": "valjean",
    "grace": "hopper",
    "xavier": "niel",
    "fifi": "brindacier"
}

print(array_of_names(persons))