from pydoc import text

#
# def unice_sortate(lista):
#     lista_sort = lista.sort()
#     set1 = set[lista_sort]
#     return set1
#
#
# print(unice_sortate([10,10,1,1,2,3]))

#
# def e_suspecte(cale):
#     return "/Temp/" in cale or "/Roaming/" in cale
#
# print(e_suspecte("/Temp/"))


# Item de cod 5. Scrie o functie numara_esecuri(linii) care primeste o lista de linii de jurnal si intoarce un dictionar adresa IP -> numarul de linii de esec de la acea adresa. O linie de esec contine 'Failed password' si 'from <IP> port'.

# import re
#
# def numara_esecuri(linii):
#     rezultat = {}
#     for linie in linii:
#         if 'Failed password' not in linie:
#             continue
#         m = re.search(r'from\s+(\S+)\s+port', linie)
#         if m:
#             ip = m.group(1)
#             rezultat[ip] = rezultat.get(ip, 0) + 1
#     return rezultat
#
#
#
def numara_esecuri(linii):
    rezultat = {}
    for linie in linii:
        if 'Failed password' in linie and ' from ' in linie and ' port' in linie:
            parti = linie.split()
            ip = parti[parti.index('from') + 1]
            rezultat[ip] = rezultat.get(ip, 0) + 1
    return rezultat