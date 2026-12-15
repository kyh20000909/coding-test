#이진 탐색의 시간 복잡도: O(logN)

#이진 탐색 소스코드: 재귀적 구현

def binary_search(array, target, start, end):
    if start > end:
        return None

    mid = (start + end) // 2

    if array[mid] == target:
        return mid

    elif array[mid] > target:
        return binary_search(array, target, start, mid - 1)

    else:
        return binary_search(array, target, mid + 1, end)

n, target = map(int, input().split())

array = list(map(int, input().split()))

result = binary_search(array, target, 0, n - 1)

if result == None:
    print("원소가 존재하지 않습니다.")
else:
    print(result + 1)

#이진 탐색 소스코드: 반복문 구현

def binary_search2(array, target, start, end):
    while start <= end:
        mid = (start + end) // 2

        if array[mid] == target:
            return mid

        elif array[mid] > target:
            end = mid - 1

        else:
            start = mid + 1
    return None

n2, target2 = map(int, input().split())

array2 = list(map(int, input().split()))

result2 = binary_search2(array2, target2, 0, n2 - 1)

if result2 == None:
    print("원소가 존재하지 않습니다.")
else:
    print(result2 + 1)

#파이썬 이진 탐색 라이브러리
#bisect_left(a, x): 정렬된 순서를 유지하면서 배열 a에 x를 삽입할 가장 왼쪽 인덱스 반환
#bisect_right(a, x): 정렬된 순서를 유지하면서 배열 a에 x를 삽입할 가장 오른쪽 인덱스 반환

from bisect import bisect_left, bisect_right

a = [1, 2, 4, 4, 8]
x = 4

print(bisect_left(a, x))
print(bisect_right(a, x))

#값이 특정 범위에 속하는 데이터 개수 구하기

def count_by_range(b, left_value, right_value):
    right_index = bisect_right(b, right_value)
    left_index = bisect_left(b, left_value)
    return right_index - left_index

b = [1, 2, 3, 3, 3, 3, 4, 4, 8, 9]

print(count_by_range(b, 4, 4))

print(count_by_range(b, -1, 3))

