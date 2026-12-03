for _ in range(5):
    for _ in range(5):
        print('*', end='')

    print()

for dan in range(2, 10):
    for gop in range(1, 10):
        print(f'{dan} x {gop} = {dan*gop}')

    print()

# Nc t mt y
s = 'Nice to meet you'
for c in s:
    if c in 'aeiou':   # N이 없으니 PRINT로 가고, 모음은 컨티뉴에 걸려서 시작점으로 되돌아 간다.
        # i += 1  # 컨티뉴의 앞에 있어야 한다. 
        continue   # break의 반대 개념.(브레이크는 스톱후 통과 개념)
        print(c, end='')

# 문제 : 다음 주어진는 리스트에서 모든 원소들의 합과 평균을 구하고 출력하라.
li = [10, 9, 5, 3, 10, 4, 6]

# 합: 정수
# 평균 : 실수

tot = 0
for n in li:
    tot += n
    print(f'{'합계':>5}: {tot}')  # 5>, 오른쪽에 5자리 확보후 오른쪽 정렬하여 출력.
    print(f'평균:{tot/len(li):8.4f}') # {데이터: 데이터를 출력할 포멧팅}  f는 실수다. float,  3d 는 3자리 정수  __7, 
#8.4f 는 전체 8자리를 확보하고, 소수점 이하는 4자리까지. 

