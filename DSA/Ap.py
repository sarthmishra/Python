def SeriesAp(A1,A2,N):
    diff = A2 - A1
    nth = A1 + (N - 1)*diff
    return nth

nth = SeriesAp(A1 = 2, A2 = 4, N = 5)
print(nth)