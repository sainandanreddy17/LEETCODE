class Solution(object):
    def canPlaceFlowers(self, flowerbed, n):
        cnt = 0
        n1 = len(flowerbed)

        for i in range(n1):
            if flowerbed[i] == 0:
                if i == 0:
                    if n1 == 1 or flowerbed[i+1] == 0:
                        cnt += 1
                        flowerbed[i] = 1

                elif i == n1-1:
                    if flowerbed[i-1] == 0:
                        cnt += 1
                        flowerbed[i] = 1

                else:
                    if flowerbed[i-1] == 0 and flowerbed[i+1] == 0:
                        cnt += 1
                        flowerbed[i] = 1

            if cnt >= n:
                return True

        return False