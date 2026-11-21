
def calculate_brightness(img):
    # Write your code here

    if not img or not img[0]:
        return -1


    m = len(img)
    n = len(img[0])

    for row in img:
        if len(row) != n:
            return -1

    sum =0

    for i in range(m):
        for j in range(n):
            if img[i][j] < 0 or img[i][j] > 255:
                return -1

            sum += img[i][j]
    

    return round(sum / (m*n) , 2)
