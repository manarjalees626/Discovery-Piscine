#!/usr/bin/env python3

#: دالة find_the_redheads تُرجع أسماء من لون شعرهم red.
def find_the_redheads(family):
    redheads = filter(lambda name: family[name] == "red", family.keys())  
    return list(redheads)  # حوّل redheads إلى قائمة
#filter تُبقي الأسماء التي يتحقق فيها الشرط، و
# list تحوّل النتيجة إلى قائمة

dupont_family = {
    "florian": "red",
    "marie": "blond",
    "virginie": "brunette",
    "david": "red",
    "franck": "red"
}

print(find_the_redheads(dupont_family))