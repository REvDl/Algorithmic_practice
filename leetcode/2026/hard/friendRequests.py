from collections import defaultdict



class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        result = []
        friends = defaultdict(set)
        rest_friends = defaultdict(set)
        for restriction in restrictions:
            first, second = restriction
            rest_friends[first].add(second)
            rest_friends[second].add(first)
        
        for request in requests:
            first, second = request
            if first not in rest_friends[second] and second not in rest_friends[first]:
                result.append(True)
                first_rest = rest_friends[first].copy()
                second_rest = rest_friends[second].copy()
                first_friends = friends[first] | {first}
                second_friends = friends[second] | {second}
                friends[first].add(second)
                friends[second].add(first)
                rest_friends[first].update(second_rest)
                rest_friends[second].update(first_rest)

                for friend in first_friends:
                    friends[friend].update(second_friends)
                    rest_friends[friend].update(second_rest)


                for friend in second_friends:
                    friends[friend].update(first_friends)
                    rest_friends[friend].update(first_rest)

                for rest in first_rest:
                    rest_friends[rest].update(second_friends)
                
                for rest in second_rest:
                    rest_friends[rest].update(first_friends)
            else:
                result.append(False)
        return result






obj = Solution()
n = 5
restrictions = [[0,1],[1,2],[2,3]]
requests = [[0,4],[1,2],[3,1],[3,4]]
print(obj.friendRequests(n, restrictions, requests))
