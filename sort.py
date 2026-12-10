#선택 정렬
#빅오 표기법: O(N^2)
array = [7, 5, 9, 0, 3, 1, 6, 2, 4, 8]

for i in range(len(array)):
    min_index = i
    for j in range(i + 1, len(array)):
        if array[min_index] > array[j]:
            min_index = j
    array[i], array[min_index] = array[min_index], array[i]

print(array)

#삽입 정렬
#빅오 표기법: O(N^2)
#최선의 경우(다 정렬이 되어 있는 경우) O(N)의 시간 복잡도를 가짐
array = [7, 5, 9, 0, 3, 1, 6, 2, 4, 8]

for i in range(1, len(array)):
    for j in range(i, 0 ,-1):
        if array[j] < array[j - 1]:
            array[j], array[j - 1] = array[j - 1], array[j]
        else:
            break

print(array)

#퀵 정렬
#빅오 표기법: O(NlogN)
#최악의 경우 O(N^2)의 시간 복잡도를 가짐
#일반적인 상황에서 가장 많이 사용되는 정렬 알고리즘

array = [5, 7, 9, 0, 3, 1, 6, 2, 4, 8]

def quick_sort(array, start, end):
    if start >= end:
        return
    pivot = start
    left = start + 1
    right = end
    while (left <= right):
        while (left <= end and array[left] <= array[pivot]):
            left += 1
        while (right > start and array[right] >= array[pivot]):
            right -= 1
        if (left > right):
            array[right], array[pivot] = array[pivot], array[right]
        else:
            array[left], array[right] = array[right], array[left]

    quick_sort(array, start, right - 1)
    quick_sort(array, right + 1, end)

quick_sort(array, 0 , len(array) - 1)
print(array)

#퀵 정렬 (파이썬의 장점을 살린 방식)

array = [5, 7, 9, 0, 3, 1, 6, 2, 4, 8]

def quick_sort2(array):
    if len(array) <= 1:
        return array

    pivot = array[0]
    tail = array[1:]

    left_side = [x for x in tail if x <= pivot]
    right_side = [x for x in tail if x > pivot]

    return quick_sort2(left_side) + [pivot] + quick_sort2(right_side)

print(quick_sort2(array))

#계수 정렬
#시간 복잡도와 공간 복잡도 모두 O(N + K)
#데이터의 개수가 N, 데이터(양수) 중 최대값이 K일 때 최악의 경우에도 수행 시간 O(N + K)를 보장
#데이터의 크기 범위가 제한되어 정수 형태로 표현할 수 있을 때 사용 가능하지만 매우 빠르게 동작하는 정렬 알고리즘

array = [7, 5, 9, 0, 3, 1, 6, 2, 9, 1, 4, 8, 0, 5, 2]
count = [o] * (max(array) + 1)

for i in range(len(array)):
    count[array[i]] += 1

for i in range(len(count)):
    for j in range(count[i])
        print(i, end = ' ')

        