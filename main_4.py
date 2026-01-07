set_ali = {"Toshkent", "Samarqand", "Buxoro", "Andijon"}
set_vali = {"Toshkent", "Farg'ona", "Buxoro", "Xiva"}

set3 = set_ali.intersection(set_vali)
print("Ikkala do'st ham borgan shaharlar:", set3)

set4 = set_ali.difference(set_vali)
print("Faqat Ali borgan shaharlar:", set4)
