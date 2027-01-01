import heapq
class Solution:
    def totalCost(self, costs: list[int], k: int, candidates: int) -> int:
        heap = [] 
        total_cost = 0

        for i in range(candidates):
            heapq.heappush(heap,(costs[i],i))
        front = i
        back = max(front+1, len(costs)-candidates)
        for j in range(back,len(costs)):
            heapq.heappush(heap,(costs[j],j))

        while k > 0:
            cost, i = heapq.heappop(heap)
            total_cost += cost
            k -= 1 

            if front < back-1:
                if i <= front:
                    front += 1
                    heapq.heappush(heap,(costs[front],front))
                else:
                    back -= 1
                    heapq.heappush(heap,(costs[back],back))

        return total_cost          