
# Program 13: Cheapest Flights Within K Stops

def cheapest_flight(n, flights, src, dst, k):
    prices = [float('inf')] * n
    prices[src] = 0

    for _ in range(k + 1):
        temp = prices.copy()

        for u, v, cost in flights:
            if prices[u] != float('inf'):
                temp[v] = min(temp[v], prices[u] + cost)

        prices = temp

    return -1 if prices[dst] == float('inf') else prices[dst]


n = int(input("Enter number of cities: "))
m = int(input("Enter number of flights: "))

flights = []
for i in range(m):
    u, v, cost = map(int, input("Enter from, to and price: ").split())
    flights.append([u, v, cost])

src = int(input("Enter source city: "))
dst = int(input("Enter destination city: "))
k = int(input("Enter maximum stops: "))

print("Cheapest Price:", cheapest_flight(n, flights, src, dst, k))
