lang = {"C", "C#", ".Net", "Java"}
lang2 = {"PHP", "SQL"}
lang3 = {"Mongo", "Postgres"}

combined_set1 = lang.union(lang2)
print('Combined Set 1 :', combined_set1)

combined_set2 = lang2 | lang3
print('Combined Set 2 :',combined_set2)