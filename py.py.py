#print the index of subarray with given sum
def subarraysum(arr, n, sum):
    #start with subarray
    for i in range(n):
        currsum = arr[i]
        #sum all subarrays starting with i
        j = i + 1
        while j <= n:
            if currsum == sum:
                print("Sum Found Between")
                print("indexes % d and % d" % (i, j - 1))
                return 1
            if currsum > sum or j == n:
                break
            currsum = currsum + arr[j]
            j += 1
    print("No subarray found")
    return 0
arr = [288,34,534,45,87,89,2,56,42,67,845,945,252,98,572,676, 320, 1]
n = len(arr)
sum = 321
subarraysum(arr, n, sum)
