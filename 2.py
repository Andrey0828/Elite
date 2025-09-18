def merge(nums1, m, nums2, n):
    i = m - 1
    j = n - 1
    k = m + n - 1

    while i >= 0 and j >= 0:
        if nums1[i] > nums2[j]:
            nums1[k] = nums1[i]
            i -= 1
        else:
            nums1[k] = nums2[j]
            j -= 1
        k -= 1

    while j >= 0:
        nums1[k] = nums2[j]
        j -= 1
        k -= 1


if __name__ == "__main__":
    nums1 = list(map(int, input("Введите набор nums1: ").split()))
    m = int(input("Введите длину nums1: "))
    nums2 = list(map(int, input("Введите набор nums2: ").split()))
    n = int(input("Введите длину nums2: "))
    merge(nums1, m, nums2, n)
    print(nums1)
