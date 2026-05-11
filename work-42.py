# ===================== 18-masala =====================
# Oxirgi elementdan kichik bo‘lgan birinchi element

a = list(map(int, input("Massivni kiriting: ").split()))
n = len(a)

topildi = False
for i in range(n):
    if a[i] < a[n-1]:
        print("Javob:", a[i])
        topildi = True
        break

if not topildi:
    print("Javob: 0")


# ===================== 19-masala =====================
# a[0] < a[i] < a[n-1] bo‘lgan oxirgi indeks

a = list(map(int, input("\nMassivni kiriting: ").split()))
n = len(a)

indeks = -1
for i in range(n):
    if a[0] < a[i] < a[n-1]:
        indeks = i

if indeks == -1:
    print("Javob: 0")
else:
    print("Javob:", indeks)


# ===================== 20-masala =====================
# K dan L gacha yig‘indi

a = list(map(int, input("\nMassivni kiriting: ").split()))
k, l = map(int, input("K va L ni kiriting: ").split())

yigindi = 0
for i in range(k, l+1):
    yigindi += a[i]

print("Javob:", yigindi)


# ===================== 21-masala =====================
# K dan L gacha o‘rta arifmetik

a = list(map(int, input("\nMassivni kiriting: ").split()))
k, l = map(int, input("K va L ni kiriting: ").split())

yigindi = 0
for i in range(k, l+1):
    yigindi += a[i]

soni = l - k + 1
print("Javob:", yigindi / soni)


# ===================== 22-masala =====================
# K va L oralig‘idan tashqari yig‘indi

a = list(map(int, input("\nMassivni kiriting: ").split()))
k, l = map(int, input("K va L ni kiriting: ").split())

yigindi = 0
for i in range(len(a)):
    if i < k or i > l:
        yigindi += a[i]

print("Javob:", yigindi)


# ===================== 23-masala =====================
# K va L dan tashqari o‘rta arifmetik

a = list(map(int, input("\nMassivni kiriting: ").split()))
k, l = map(int, input("K va L ni kiriting: ").split())

yigindi = 0
soni = 0

for i in range(len(a)):
    if i < k or i > l:
        yigindi += a[i]
        soni += 1

if soni == 0:
    print("Javob: 0")
else:
    print("Javob:", yigindi / soni)


# ===================== 24-masala =====================
# Arifmetik progressiya tekshirish

a = list(map(int, input("\nMassivni kiriting: ").split()))
n = len(a)

d = a[1] - a[0]
ok = True

for i in range(1, n-1):
    if a[i+1] - a[i] != d:
        ok = False
        break

if ok:
    print("Javob:", d)
else:
    print("Javob: 0")


# ===================== 25-masala =====================
# Geometrik progressiya tekshirish

a = list(map(int, input("\nMassivni kiriting: ").split()))
n = len(a)

if a[0] == 0:
    print("Javob: 0")
else:
    r = a[1] / a[0]
    ok = True

    for i in range(1, n-1):
        if a[i] == 0 or a[i+1] / a[i] != r:
            ok = False
            break

    if ok:
        print("Javob:", r)
    else:
        print("Javob: 0")